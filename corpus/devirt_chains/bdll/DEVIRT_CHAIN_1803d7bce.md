# Devirtualized pseudocode — chain bdll_1803d7bce

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d7bce` |
| seed | `0x6b11c7795af91d0e` |
| insns_emulated | `4000` |
| expected_insns | `3393` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x83daadd8b637a678` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2953 |
| raw mem_writes | 4419 |
| stmts after lifting | 7372 |
| constant-only writes before fold | 5009 |
| constant-only writes after fold  | 5009 |
| byte-stores coalesced | 311 |
| stmts killed by DCE | 3730 |
| CSE duplicate RHS avoided | 178 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0xe762d031664fe089
   rcx = 0x0
   rdx = 0xffffffff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x83daadd8b637a67a
```

## CSE common sub-expressions

```
    t1 = (v3327 - v3347)
    t2 = (v3368 + v3349)
    t3 = (v6969 >> 0x2)
    t4 = zext<?>(v6995)
    t5 = zext<?>(v7069)
    t6 = zext<?>(v7079)
    t7 = zext<?>(v7087)
    t8 = zext<?>(v7096)
    t9 = zext<?>(v7105)
   t10 = zext<?>(v7108)
   t11 = zext<?>(v7119)
   t12 = zext<?>(v7124)
   t13 = zext<?>(v7132)
   t14 = zext<?>(v7140)
   t15 = zext<?>(v7210)
   t16 = zext<?>(v7247)
   t17 = concat(0x0, (((~(v7278) & ~(v7282)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v7312)
   t19 = zext<?>(v7323)
   t20 = zext<?>(v7356)
   t21 = concat(0x0, ((v7373 == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v7381)
   t23 = zext<?>(v7389)
   t24 = zext<?>(v7394)
   t25 = zext<?>(v7403)
   t26 = concat(0x0, (((~(v7420) & ~(v7424)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v7437)
   t28 = zext<?>(v7447)
   t29 = zext<?>(v7456)
   t30 = zext<?>(v7467)
   t31 = zext<?>(v7475)
   t32 = zext<?>(v7509)
   t33 = zext<?>(v7546)
   t34 = zext<?>(v7582)
   t35 = zext<?>(v7590)
   t36 = concat(0x0, (((~(v7609) & ~(v7613)) == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v7619)
   t38 = concat(0x0, ((v7634 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v7638)
   t40 = zext<?>(v7646)
   t41 = zext<?>(v7654)
   t42 = concat(0x0, ((v7674 == 1) ? 0x1 : 0x0))
   t43 = concat(0x0, ((v7694 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v7698)
   t45 = zext<?>(v7706)
   t46 = zext<?>(v7787)
   t47 = zext<?>(v7795)
   t48 = zext<?>(v7798)
   t49 = concat(0x0, (((~(v7815) & ~(v7819)) == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v7823)
   t51 = zext<?>(v7826)
   t52 = zext<?>(v7835)
   t53 = concat(0x0, ((v7856 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v7860)
   t55 = zext<?>(v7868)
   t56 = zext<?>(v7876)
   t57 = zext<?>(v7885)
   t58 = zext<?>(v7894)
   t59 = zext<?>(v7903)
   t60 = zext<?>(v7913)
   t61 = zext<?>(v7923)
   t62 = zext<?>(v7932)
   t63 = zext<?>(v7935)
   t64 = zext<?>(v8099)
   t65 = (v8570 - v8563)
   t66 = (v8580 + v8572)
   t67 = (v8603 - v8590)
   t68 = (v8619 + v8611)
   t69 = (v8590 + v8563)
   t70 = (v8637 + v8629)
   t71 = zext<?>(v9517)
   t72 = concat(extract<63:8>(v9518), extract<7:0>(v9517))
   t73 = zext<?>(v9784)
   t74 = zext<?>(v9835)
   t75 = concat(extract<63:8>(v9518), (extract<7:0>(v9517) & 0x17))
   t76 = zext<?>(v9857)
   t77 = concat(extract<63:8>(v9518), ((extract<7:0>(v9517) & 0x17) + 0x7))
   t78 = concat(extract<63:8>(v9836), ((v9874 == 0) ? 0x1 : 0x0))
   t79 = concat(extract<63:8>(v9836), (((v9874 == 0) ? 0x1 : 0x0) - zext<?>(v9880)))
   t80 = concat(extract<63:8>(v9836), ((((v9874 == 0) ? 0x1 : 0x0) - zext<?>(v9880)) << 0x5))
   t81 = concat(extract<63:8>(v9836), (((((v9874 == 0) ? 0x1 : 0x0) - zext<?>(v9880)) << 0x5) | extract<7:0>((0x8 + v9850))))
   t82 = zext<?>(v9916)
   t83 = zext<?>(v9924)
   t84 = zext<?>(v9935)
   t85 = zext<?>(v9940)
   t86 = zext<?>(v9999)
   t87 = zext<?>(v10014)
   t88 = concat(0x0, (((~(v10987) & ~(v10991)) == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v11374)
   t90 = zext<?>(v11403)
   t91 = concat(0x0, ((v11429 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v11698)
   t93 = concat(0x0, (((~(v11726) & ~(v11730)) == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v11743)
   t95 = zext<?>(v11751)
   t96 = zext<?>(v11763)
   t97 = zext<?>(v11780)
   t98 = zext<?>(v11802)
   t99 = zext<?>(v11813)
  t100 = zext<?>(v11822)
  t101 = zext<?>(v11833)
  t102 = zext<?>(v11841)
  t103 = zext<?>(v11917)
  t104 = zext<?>(v11932)
  t105 = zext<?>(v13059)
  t106 = zext<?>(v13062)
  t107 = concat(0x0, ((v13083 == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v13087)
  t109 = concat(0x0, (((~(v13106) & ~(v13110)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v13127)
  t111 = zext<?>(v13481)
  t112 = concat(0x0, ((v13520 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v13524)
  t114 = concat(0x0, ((v13543 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v13551)
  t116 = zext<?>(v13790)
  t117 = zext<?>(v13798)
  t118 = zext<?>(v13823)
  t119 = zext<?>(v13838)
  t120 = concat(extract<63:16>(v13841), (extract<15:0>(v11763) + extract<15:0>(v11732)))
  t121 = concat(0x0, ((v13849 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v13853)
  t123 = concat(0x0, (((~(v13872) & ~(v13876)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v13880)
  t125 = zext<?>(v13888)
  t126 = zext<?>(v13897)
  t127 = zext<?>(v13906)
  t128 = zext<?>(v13915)
  t129 = zext<?>(v13927)
  t130 = zext<?>(v13935)
  t131 = zext<?>(v13945)
  t132 = concat(extract<63:8>(v13854), (((((v9874 == 0) ? 0x1 : 0x0) - zext<?>(v9880)) << 0x5) | extract<7:0>((0x8 + v9850))))
  t133 = zext<?>(v13956)
  t134 = zext<?>(v13966)
  t135 = zext<?>(v13969)
  t136 = zext<?>(v13977)
  t137 = zext<?>(v13990)
  t138 = zext<?>(v14001)
  t139 = zext<?>(v14009)
  t140 = zext<?>(v14019)
  t141 = zext<?>(v14029)
  t142 = zext<?>(v14037)
  t143 = zext<?>(v14046)
  t144 = zext<?>(v14055)
  t145 = zext<?>(v14058)
  t146 = zext<?>(v14069)
  t147 = zext<?>(v14074)
  t148 = zext<?>(v14082)
  t149 = zext<?>(v14090)
  t150 = zext<?>(v14102)
  t151 = zext<?>(v14110)
  t152 = concat(0x0, (((~(v14128) & ~(v14132)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v14150)
  t154 = zext<?>(v14161)
  t155 = zext<?>(v14176)
  t156 = concat(0x0, ((v14194 == 1) ? 0x1 : 0x0))
  t157 = concat(0x0, (((~(v14218) & ~(v14222)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v14233)
  t159 = zext<?>(v14242)
  t160 = zext<?>(v14250)
  t161 = zext<?>(v14255)
  t162 = zext<?>(v14276)
  t163 = zext<?>(v14284)
  t164 = concat(0x0, (((~(v14302) & ~(v14306)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v14310)
  t166 = zext<?>(v14333)
  t167 = zext<?>(v14341)
  t168 = zext<?>(v14350)
  t169 = zext<?>(v14358)
  t170 = zext<?>(v14366)
  t171 = zext<?>(v14377)
  t172 = zext<?>(v14384)
  t173 = zext<?>(v14392)
  t174 = zext<?>(v14401)
  t175 = zext<?>(v14412)
  t176 = zext<?>(v14420)
  t177 = zext<?>(v14428)
  t178 = concat(0x0, (((~(v14449) & ~(v14453)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v14477)
  t180 = concat(0x0, ((v14498 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v14502)
  t182 = zext<?>(v14510)
  t183 = zext<?>(v14518)
  t184 = concat(0x0, ((v14539 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v14543)
  t186 = concat(0x0, ((v14562 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v14570)
  t188 = concat(0x0, (((~(v14587) & ~(v14591)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v14606)
  t190 = zext<?>(v14609)
  t191 = zext<?>(v14618)
  t192 = concat(0x0, ((v14639 == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v14643)
  t194 = zext<?>(v14651)
  t195 = zext<?>(v14659)
  t196 = zext<?>(v14668)
  t197 = zext<?>(v14676)
  t198 = zext<?>(v14681)
  t199 = concat(0x0, (((~(v14698) & ~(v14702)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v14713)
  t201 = concat(extract<63:16>(v14716), (extract<15:0>(v14308) + extract<15:0>(v14255)))
  t202 = concat(0x0, ((v14724 == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v14728)
  t204 = zext<?>(v14736)
  t205 = zext<?>(v14744)
  t206 = zext<?>(v14753)
  t207 = zext<?>(v14762)
  t208 = zext<?>(v14771)
  t209 = zext<?>(v14781)
  t210 = zext<?>(v14789)
  t211 = zext<?>(v14799)
  t212 = zext<?>(v14808)
  t213 = (v14816 * v14809)
  t214 = zext<?>(v14826)
  t215 = (v14827 * 0x59b60cc3)
  t216 = (v14834 + v14818)
  t217 = zext<?>(v14848)
  t218 = zext<?>(v14855)
  t219 = zext<?>(v14865)
  t220 = zext<?>(v14873)
  t221 = zext<?>(v14876)
  t222 = concat(0x0, ((v14893 == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v14903)
  t224 = zext<?>(v14914)
  t225 = zext<?>(v14919)
  t226 = zext<?>(v14927)
  t227 = zext<?>(v14937)
  t228 = zext<?>(v14940)
  t229 = zext<?>(v14948)
  t230 = zext<?>(v14959)
  t231 = zext<?>(v14968)
  t232 = zext<?>(v14975)
  t233 = zext<?>(v14985)
  t234 = zext<?>(v14995)
  t235 = zext<?>(v15016)
  t236 = zext<?>(v15024)
  t237 = zext<?>(v15032)
  t238 = zext<?>(v15040)
  t239 = zext<?>(v15050)
  t240 = zext<?>(v15058)
  t241 = zext<?>(v15066)
  t242 = zext<?>(v15083)
  t243 = zext<?>(v15102)
  t244 = zext<?>(v15111)
  t245 = concat(0x0, (((~(v15130) & ~(v15134)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v15149)
  t247 = zext<?>(v15154)
  t248 = zext<?>(v15182)
  t249 = (v14838 >> 0x16)
  t250 = concat(0x0, ((v15208 == 1) ? 0x1 : 0x0))
  t251 = concat(0x0, ((v15228 == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v15232)
  t253 = zext<?>(v15240)
  t254 = zext<?>(v15248)
  t255 = zext<?>(v15259)
  t256 = zext<?>(v15264)
  t257 = zext<?>(v15272)
  t258 = zext<?>(v15282)
  t259 = zext<?>(v15291)
  t260 = zext<?>(v15299)
  t261 = zext<?>(v15302)
  t262 = zext<?>(v15315)
  t263 = zext<?>(v15325)
  t264 = zext<?>(v15333)
  t265 = zext<?>(v15341)
  t266 = zext<?>(v15351)
  t267 = zext<?>(v15361)
  t268 = concat(0x0, (((~(v15387) & ~(v15391)) == 1) ? 0x1 : 0x0))
  t269 = zext<?>(v15395)
  t270 = zext<?>(v15422)
  t271 = zext<?>(v15432)
  t272 = zext<?>(v15440)
  t273 = zext<?>(v15450)
  t274 = zext<?>(v15458)
  t275 = zext<?>(v15468)
  t276 = zext<?>(v15471)
  t277 = zext<?>(v15480)
  t278 = zext<?>(v15483)
  t279 = zext<?>(v15492)
  t280 = zext<?>(v15503)
  t281 = zext<?>(v15525)
  t282 = zext<?>(v15532)
  t283 = zext<?>(v15540)
  t284 = concat(0x0, (((~(v15559) & ~(v15563)) == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v15571)
  t286 = zext<?>(v15587)
  t287 = concat(0x0, (((~(v15611) & ~(v15615)) == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v15635)
  t289 = zext<?>(v15647)
  t290 = concat(extract<63:16>(v15648), (extract<15:0>(v15647) + zext<?>(v15657)))
  t291 = zext<?>(v15673)
  t292 = zext<?>(v15681)
  t293 = zext<?>(v15684)
  t294 = zext<?>(v15695)
  t295 = zext<?>(v15703)
  t296 = zext<?>(v15711)
  t297 = concat(0x0, ((v15732 == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v15736)
  t299 = zext<?>(v15746)
  t300 = zext<?>(v15757)
  t301 = concat(0x0, (((~(v15774) & ~(v15778)) == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v15782)
  t303 = concat(0x0, ((v15802 == 1) ? 0x1 : 0x0))
  t304 = zext<?>(v15806)
  t305 = concat(0x0, (((~(v15823) & ~(v15827)) == 1) ? 0x1 : 0x0))
  t306 = zext<?>(v15831)
  t307 = zext<?>(v15839)
  t308 = zext<?>(v15848)
  t309 = zext<?>(v15857)
  t310 = zext<?>(v15866)
  t311 = zext<?>(v15877)
  t312 = zext<?>(v15885)
  t313 = zext<?>(v15893)
  t314 = zext<?>(v15904)
  t315 = zext<?>(v15912)
  t316 = zext<?>(v15922)
  t317 = zext<?>(v15930)
  t318 = zext<?>(v15943)
  t319 = zext<?>(v15946)
  t320 = zext<?>(v15955)
  t321 = zext<?>(v15965)
  t322 = zext<?>(v15976)
  t323 = zext<?>(v15987)
  t324 = zext<?>(v15995)
  t325 = zext<?>(v16004)
  t326 = zext<?>(v16015)
  t327 = zext<?>(v16024)
  t328 = zext<?>(v16037)
  t329 = zext<?>(v16052)
  t330 = zext<?>(v16060)
  t331 = concat(0x0, (((~(v16077) & ~(v16081)) == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v16085)
  t333 = concat(0x0, ((v16108 == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v16112)
  t335 = zext<?>(v16120)
  t336 = zext<?>(v16130)
  t337 = zext<?>(v16138)
  t338 = zext<?>(v16146)
  t339 = zext<?>(v16149)
  t340 = zext<?>(v16158)
  t341 = concat(extract<63:16>(v16159), (extract<15:0>(v16158) + zext<?>(v16168)))
  t342 = zext<?>(v16182)
  t343 = zext<?>(v16190)
  t344 = zext<?>(v16193)
  t345 = zext<?>(v16201)
  t346 = zext<?>(v16209)
  t347 = zext<?>(v16217)
  t348 = concat(0x0, (((~(v16236) & ~(v16240)) == 1) ? 0x1 : 0x0))
  t349 = concat(0x0, ((v16269 == 1) ? 0x1 : 0x0))
  t350 = zext<?>(v16273)
  t351 = zext<?>(v16281)
  t352 = zext<?>(v16289)
  t353 = zext<?>(v16298)
  t354 = zext<?>(v16307)
  t355 = zext<?>(v16316)
  t356 = zext<?>(v16325)
  t357 = zext<?>(v16336)
  t358 = zext<?>(v16347)
  t359 = zext<?>(v16355)
  t360 = zext<?>(v16363)
  t361 = zext<?>(v16372)
  t362 = zext<?>(v16382)
  t363 = zext<?>(v16392)
  t364 = zext<?>(v16401)
  t365 = zext<?>(v16410)
  t366 = zext<?>(v16421)
  t367 = zext<?>(v16434)
  t368 = zext<?>(v16442)
  t369 = zext<?>(v16447)
  t370 = zext<?>(v16455)
  t371 = zext<?>(v16467)
  t372 = zext<?>(v16475)
  t373 = zext<?>(v16485)
  t374 = concat(0x0, (((~(v16502) & ~(v16506)) == 1) ? 0x1 : 0x0))
  t375 = concat(0x0, (((~(v16519) & ~(v16523)) == 1) ? 0x1 : 0x0))
  t376 = zext<?>(v16544)
  t377 = zext<?>(v16553)
  t378 = zext<?>(v16564)
  t379 = zext<?>(v16573)
  t380 = zext<?>(v16584)
  t381 = zext<?>(v16592)
  t382 = zext<?>(v16600)
  t383 = zext<?>(v16608)
  t384 = concat(0x0, (((~(v16625) & ~(v16629)) == 1) ? 0x1 : 0x0))
  t385 = zext<?>(v16640)
  t386 = concat(extract<63:16>(v16641), (extract<15:0>(v16508) + extract<15:0>(v16485)))
  t387 = concat(0x0, ((v16649 == 1) ? 0x1 : 0x0))
  t388 = zext<?>(v16653)
  t389 = zext<?>(v16661)
  t390 = zext<?>(v16676)
  t391 = concat(extract<63:16>(v16677), (extract<15:0>(v16529) + extract<15:0>(v16455)))
  t392 = concat(0x0, ((v16685 == 1) ? 0x1 : 0x0))
  t393 = zext<?>(v16689)
  t394 = concat(0x0, (((~(v16706) & ~(v16710)) == 1) ? 0x1 : 0x0))
  t395 = zext<?>(v16735)
  t396 = zext<?>(v16743)
  t397 = zext<?>(v16752)
  t398 = zext<?>(v16761)
  t399 = zext<?>(v16772)
  t400 = zext<?>(v16780)
  t401 = zext<?>(v16788)
  t402 = zext<?>(v16798)
  t403 = zext<?>(v16806)
  t404 = (v16814 * v16807)
  t405 = (v16799 * 0xffffffffef3e54fd)
  t406 = (v16820 + v16816)
  t407 = zext<?>(v16834)
  t408 = concat(extract<63:8>(v16837), (extract<7:0>((v16824 + v16832)) & 0x2))
  t409 = concat(extract<63:8>(v16837), (0x2 * (extract<7:0>((v16824 + v16832)) & 0x2)))
  t410 = zext<?>(v16854)
  t411 = concat(extract<63:8>(v16855), (extract<7:0>((0x2 + v16835)) - (0x2 * (extract<7:0>((v16824 + v16832)) & 0x2))))
  t412 = zext<?>(v16869)
  t413 = concat(extract<63:8>(v16877), (extract<7:0>((v16824 + v16832)) & 0x1f))
  t414 = concat(extract<63:8>(v16857), (extract<7:0>((0x2 + v16835)) & 0x1f))
  t415 = concat(extract<63:8>(v16893), (extract<7:0>((v16824 + v16832)) >> 0x5))
  t416 = concat(extract<63:8>(v16893), ((extract<7:0>((v16824 + v16832)) >> 0x5) + zext<?>(v16904)))
  t417 = concat(extract<63:8>(v16855), ((extract<7:0>((0x2 + v16835)) - (0x2 * (extract<7:0>((v16824 + v16832)) & 0x2))) & 0x1f))
  t418 = concat(extract<63:8>(v16893), (((extract<7:0>((v16824 + v16832)) >> 0x5) + zext<?>(v16904)) - zext<?>(v16927)))
  t419 = concat(extract<63:8>(v16893), ((((extract<7:0>((v16824 + v16832)) >> 0x5) + zext<?>(v16904)) - zext<?>(v16927)) << 0x5))
  t420 = concat(extract<63:8>(v16893), (((((extract<7:0>((v16824 + v16832)) >> 0x5) + zext<?>(v16904)) - zext<?>(v16927)) << 0x5) | ((extract<7:0>((0x2 + v16835)) - (0x2 * (extract<7:0>((v16824 + v16832)) & 0x2))) & 0x1f)))
  t421 = zext<?>(v17097)
  t422 = zext<?>(v17102)
  t423 = zext<?>(v17110)
  t424 = zext<?>(v17118)
  t425 = zext<?>(v17138)
  t426 = zext<?>(v17147)
  t427 = zext<?>(v17155)
  t428 = zext<?>(v17158)
  t429 = concat(0x0, ((v17184 == 1) ? 0x1 : 0x0))
  t430 = zext<?>(v17192)
  t431 = concat(extract<63:16>(v17209), ((extract<15:0>(v17192) + 0x51f) + zext<?>(v17203)))
  t432 = zext<?>(v17219)
  t433 = zext<?>(v17222)
  t434 = concat(extract<63:16>(v17209), (((extract<15:0>(v17192) + 0x51f) + zext<?>(v17203)) - zext<?>(v17232)))
  t435 = zext<?>(v17246)
  t436 = zext<?>(v17249)
  t437 = zext<?>(v17257)
  t438 = zext<?>(v17265)
  t439 = (v16824 >> 0x16)
  t440 = zext<?>(v17282)
  t441 = zext<?>(v17296)
  t442 = concat(0x0, ((v17313 == 1) ? 0x1 : 0x0))
  t443 = concat(0x0, ((v17326 == 1) ? 0x1 : 0x0))
  t444 = zext<?>(v17332)
  t445 = zext<?>(v17340)
  t446 = zext<?>(v17348)
  t447 = concat(extract<63:16>(v17376), ((extract<15:0>(v17348) + 0x214) + zext<?>(v17370)))
  t448 = concat(extract<63:16>(v17376), (((extract<15:0>(v17348) + 0x214) + zext<?>(v17370)) - zext<?>(v17388)))
  t449 = zext<?>(v17410)
  t450 = zext<?>(v17420)
  t451 = zext<?>(v17430)
  t452 = zext<?>(v17439)
  t453 = zext<?>(v17830)
  t454 = (v19269 - v3833)
  t455 = (v19284 + v19276)
  t456 = (v19311 * v19313)
  t457 = (v19313 - v19303)
  t458 = (v19319 + v19327)
  t459 = (v19337 - v3820)
  t460 = (v19394 - v19366)
  t461 = (v19410 + v19402)
  t462 = (v19315 - v19303)
  t463 = (v19428 - v19366)
  t464 = (v19366 + v19424)
  t465 = (v19412 - v19424)
  t466 = (v19436 - v19424)
  t467 = (v19329 - v19444)
  t468 = (v19506 + v19327)
  t469 = (v19303 + v19444)
  t470 = (v19584 + v19576)
  t471 = (v19349 + v3820)
  t472 = (v19627 - v19619)
  t473 = (v19643 - v19619)
  t474 = (v19653 + v19677)
  t475 = (v19661 - v19689)
  t476 = (v19679 - v19689)
  t477 = (v19669 + v19689)
  t478 = (v19353 + v3833)
  t479 = (v19813 - v19805)
  t480 = (v19833 - v19840)
  t481 = (v19856 + v19848)
  t482 = (v19880 - v19872)
  t483 = (v19894 - v19868)
  t484 = (v19868 + v19840)
  t485 = zext<?>(v19940)
  t486 = zext<?>(v19948)
  t487 = zext<?>(v19959)
  t488 = zext<?>(v19969)
  t489 = zext<?>(v19977)
  t490 = zext<?>(v19986)
  t491 = (v19987 + 0x2)
  t492 = (v20003 - v17119)
  t493 = concat(0x0, ((v20022 == 1) ? 0x1 : 0x0))
  t494 = zext<?>(v20038)
  t495 = (v20005 & v20060)
  t496 = (v20039 << 0x29)
  t497 = (v20062 | v20069)
  t498 = (v20083 * v20076)
  t499 = (v20085 - v19930)
  t500 = (v20076 - v19930)
  t501 = (v20239 - v20241)
  t502 = (v20251 + v20243)
  t503 = (v20374 - v20376)
  t504 = (v20429 >> 0x38)
  t505 = (v20457 * v20431)
  t506 = (v20459 - v20427)
  t507 = (v20431 - v20427)
  t508 = extract<63:56>(v2059)
  t509 = extract<55:48>(v2059)
  t510 = extract<47:40>(v2059)
  t511 = extract<39:32>(v2059)
  t512 = extract<31:24>(v2059)
  t513 = extract<23:16>(v2059)
  t514 = extract<15:8>(v2059)
  t515 = extract<63:56>(v2050)
  t516 = extract<55:48>(v2050)
  t517 = extract<47:40>(v2050)
  t518 = extract<39:32>(v2050)
  t519 = extract<31:24>(v2050)
  t520 = extract<23:16>(v2050)
  t521 = extract<15:8>(v2050)
  t522 = extract<63:56>(v2056)
  t523 = extract<55:48>(v2056)
  t524 = extract<47:40>(v2056)
  t525 = extract<39:32>(v2056)
  t526 = extract<31:24>(v2056)
  t527 = extract<23:16>(v2056)
  t528 = extract<15:8>(v2056)
  t529 = extract<63:56>(v2048)
  t530 = extract<55:48>(v2048)
  t531 = extract<47:40>(v2048)
  t532 = extract<39:32>(v2048)
  t533 = extract<31:24>(v2048)
  t534 = extract<23:16>(v2048)
  t535 = extract<15:8>(v2048)
  t536 = extract<63:56>(v2049)
  t537 = extract<55:48>(v2049)
  t538 = extract<47:40>(v2049)
  t539 = extract<39:32>(v2049)
  t540 = extract<31:24>(v2049)
  t541 = extract<23:16>(v2049)
  t542 = extract<15:8>(v2049)
  t543 = extract<63:56>(v2055)
  t544 = extract<55:48>(v2055)
  t545 = extract<47:40>(v2055)
  t546 = extract<39:32>(v2055)
  t547 = extract<31:24>(v2055)
  t548 = extract<23:16>(v2055)
  t549 = extract<15:8>(v2055)
  t550 = extract<63:56>(v2054)
  t551 = extract<55:48>(v2054)
  t552 = extract<47:40>(v2054)
  t553 = extract<39:32>(v2054)
  t554 = extract<31:24>(v2054)
  t555 = extract<23:16>(v2054)
  t556 = extract<15:8>(v2054)
  t557 = extract<63:56>(v2051)
  t558 = extract<55:48>(v2051)
  t559 = extract<47:40>(v2051)
  t560 = extract<39:32>(v2051)
  t561 = extract<31:24>(v2051)
  t562 = extract<23:16>(v2051)
  t563 = extract<15:8>(v2051)
  t564 = extract<63:56>(v2247)
  t565 = extract<55:48>(v2247)
  t566 = extract<47:40>(v2247)
  t567 = extract<39:32>(v2247)
  t568 = extract<31:24>(v2247)
  t569 = extract<23:16>(v2247)
  t570 = extract<15:8>(v2247)
  t571 = extract<63:56>(v2058)
  t572 = extract<55:48>(v2058)
  t573 = extract<47:40>(v2058)
  t574 = extract<39:32>(v2058)
  t575 = extract<31:24>(v2058)
  t576 = extract<23:16>(v2058)
  t577 = extract<15:8>(v2058)
  t578 = extract<63:56>(v2053)
  t579 = extract<55:48>(v2053)
  t580 = extract<47:40>(v2053)
  t581 = extract<39:32>(v2053)
  t582 = extract<31:24>(v2053)
  t583 = extract<23:16>(v2053)
  t584 = extract<15:8>(v2053)
  t585 = extract<63:56>(v2057)
  t586 = extract<55:48>(v2057)
  t587 = extract<47:40>(v2057)
  t588 = extract<39:32>(v2057)
  t589 = extract<31:24>(v2057)
  t590 = extract<23:16>(v2057)
  t591 = extract<15:8>(v2057)
  t592 = extract<63:56>(v3347)
  t593 = extract<55:48>(v3347)
  t594 = extract<47:40>(v3347)
  t595 = extract<39:32>(v3347)
  t596 = extract<31:24>(v3347)
  t597 = extract<23:16>(v3347)
  t598 = extract<15:8>(v3347)
  t599 = extract<63:56>(v3529)
  t600 = extract<55:48>(v3529)
  t601 = extract<47:40>(v3529)
  t602 = extract<39:32>(v3529)
  t603 = extract<31:24>(v3529)
  t604 = extract<23:16>(v3529)
  t605 = extract<15:8>(v3529)
  t606 = extract<63:56>(v3729)
  t607 = extract<55:48>(v3729)
  t608 = extract<47:40>(v3729)
  t609 = extract<39:32>(v3729)
  t610 = extract<31:24>(v3729)
  t611 = extract<23:16>(v3729)
  t612 = extract<15:8>(v3729)
  t613 = extract<63:56>(v3742)
  t614 = extract<55:48>(v3742)
  t615 = extract<47:40>(v3742)
  t616 = extract<39:32>(v3742)
  t617 = extract<31:24>(v3742)
  t618 = extract<23:16>(v3742)
  t619 = extract<15:8>(v3742)
  t620 = extract<63:56>(v3755)
  t621 = extract<55:48>(v3755)
  t622 = extract<47:40>(v3755)
  t623 = extract<39:32>(v3755)
  t624 = extract<31:24>(v3755)
  t625 = extract<23:16>(v3755)
  t626 = extract<15:8>(v3755)
  t627 = extract<63:56>(v3768)
  t628 = extract<55:48>(v3768)
  t629 = extract<47:40>(v3768)
  t630 = extract<39:32>(v3768)
  t631 = extract<31:24>(v3768)
  t632 = extract<23:16>(v3768)
  t633 = extract<15:8>(v3768)
  t634 = extract<63:56>(v3794)
  t635 = extract<55:48>(v3794)
  t636 = extract<47:40>(v3794)
  t637 = extract<39:32>(v3794)
  t638 = extract<31:24>(v3794)
  t639 = extract<23:16>(v3794)
  t640 = extract<15:8>(v3794)
  t641 = extract<63:56>(v3807)
  t642 = extract<55:48>(v3807)
  t643 = extract<47:40>(v3807)
  t644 = extract<39:32>(v3807)
  t645 = extract<31:24>(v3807)
  t646 = extract<23:16>(v3807)
  t647 = extract<15:8>(v3807)
  t648 = extract<63:56>(v3833)
  t649 = extract<55:48>(v3833)
  t650 = extract<47:40>(v3833)
  t651 = extract<39:32>(v3833)
  t652 = extract<31:24>(v3833)
  t653 = extract<23:16>(v3833)
  t654 = extract<15:8>(v3833)
  t655 = (extract<31:0>(v6971) * 0xc1e15951)
  t656 = (v6995 & 0x7ff)
  t657 = (v6995 & 0x1c2)
  t658 = (v7079 + v7079)
  t659 = -(v7087)
  t660 = extract<31:0>((v7027 + v7097))
  t661 = (v7105 + 0x5c2)
  t662 = extract<31:0>((v7027 + v7117))
  t663 = (v7119 & 0x7ff)
  t664 = (v7108 & 0x7ff)
  t665 = extract<63:56>(v7023)
  t666 = extract<55:48>(v7023)
  t667 = extract<47:40>(v7023)
  t668 = extract<39:32>(v7023)
  t669 = extract<31:24>(v6995)
  t670 = extract<23:16>(v6995)
  t671 = extract<15:8>(v6995)
  t672 = (v6995 >> 0xb)
  t673 = extract<63:56>(v7211)
  t674 = extract<55:48>(v7211)
  t675 = extract<47:40>(v7211)
  t676 = extract<39:32>(v7211)
  t677 = extract<31:24>(v7210)
  t678 = extract<23:16>(v7210)
  t679 = extract<15:8>(v7210)
  t680 = (v6995 >> 0xa)
  t681 = extract<31:24>(v7247)
  t682 = extract<23:16>(v7247)
  t683 = extract<15:8>(v7247)
  t684 = extract<7:0>(v7247)
  t685 = -(extract<15:0>(v7069))
  t686 = (v7210 + extract<31:0>(v7284))
  t687 = (v7312 & 0x7ff)
  t688 = extract<31:24>(v7323)
  t689 = extract<23:16>(v7323)
  t690 = extract<15:8>(v7323)
  t691 = (v7132 - 0x5c2)
  t692 = (v7124 >> 0xa)
  t693 = extract<31:0>((v7382 + (v7346 * 0x2)))
  t694 = (v7312 + extract<31:0>(v7379))
  t695 = (v7389 & 0x355)
  t696 = (extract<15:0>(v7140) - extract<15:0>(v7132))
  t697 = extract<31:0>(v7426)
  t698 = extract<31:0>((v7395 + v7435))
  t699 = extract<31:24>((v7395 + v7435))
  t700 = extract<23:16>((v7395 + v7435))
  t701 = extract<15:8>((v7395 + v7435))
  t702 = (v7437 - extract<31:0>(v7426))
  t703 = (v7447 - v7403)
  t704 = (v7456 << 0xb)
  t705 = (v7467 | v7140)
  t706 = (v6995 >> 0x16)
  t707 = extract<63:56>(v7510)
  t708 = extract<55:48>(v7510)
  t709 = extract<47:40>(v7510)
  t710 = extract<39:32>(v7510)
  t711 = extract<31:24>(v7509)
  t712 = extract<23:16>(v7509)
  t713 = extract<15:8>(v7509)
  t714 = (v6995 >> 0x15)
  t715 = extract<31:24>(v7546)
  t716 = extract<23:16>(v7546)
  t717 = extract<15:8>(v7546)
  t718 = extract<7:0>(v7546)
  t719 = (v7437 & 0x7ff)
  t720 = (v7456 & 0x7ff)
  t721 = -(extract<15:0>(v7323))
  t722 = extract<31:0>((v7284 + v7617))
  t723 = (v7619 & 0x7ff)
  t724 = (extract<31:0>(v7636) & extract<31:0>(v7284))
  t725 = (v7638 | extract<31:0>(v7615))
  t726 = (v7646 + v7509)
  t727 = (v7582 - 0x5aa)
  t728 = (v7394 & 0x7ff)
  t729 = (extract<31:0>(v7696) & extract<31:0>(v7379))
  t730 = (v7698 | extract<31:0>(v7680))
  t731 = (v7356 >> 0xa)
  t732 = extract<31:0>((v7788 + (v7779 * 0x2)))
  t733 = (v7795 & 0x265)
  t734 = (extract<15:0>(v7590) - extract<15:0>(v7582))
  t735 = (v7403 + v7823)
  t736 = -(v7826)
  t737 = (v7835 & 0x7ff)
  t738 = (extract<31:0>(v7858) & v7823)
  t739 = (v7860 | extract<31:0>(v7821))
  t740 = (v7868 + v7798)
  t741 = (v7654 + v7706)
  t742 = (v7885 - v7876)
  t743 = (v7894 << 0x16)
  t744 = (v7475 & 0x3fffff)
  t745 = (v7913 - extract<31:0>(v7921))
  t746 = extract<31:0>((v7904 + v7924))
  t747 = (v7932 + 0xcc800000)
  t748 = extract<31:0>(v7921)
  t749 = extract<31:24>(v7921)
  t750 = extract<23:16>(v7921)
  t751 = extract<15:8>(v7921)
  t752 = extract<7:0>(v7921)
  t753 = extract<63:56>(v8651)
  t754 = extract<55:48>(v8651)
  t755 = extract<47:40>(v8651)
  t756 = extract<39:32>(v8651)
  t757 = extract<31:24>(v8651)
  t758 = extract<23:16>(v8651)
  t759 = extract<15:8>(v8651)
  t760 = extract<63:56>(v9207)
  t761 = extract<55:48>(v9207)
  t762 = extract<47:40>(v9207)
  t763 = extract<39:32>(v9207)
  t764 = (v6995 >> 0x1f)
  t765 = extract<31:24>(v9784)
  t766 = extract<23:16>(v9784)
  t767 = extract<15:8>(v9784)
  t768 = extract<31:24>(v9835)
  t769 = extract<23:16>(v9835)
  t770 = extract<15:8>(v9835)
  t771 = extract<31:0>((0x8 + v9850))
  t772 = (((extract<7:0>(v9517) & 0x17) + 0x7) - 0x1f)
  t773 = (((extract<7:0>(v9517) & 0x17) + 0x7) - extract<7:0>((0x8 + v9850)))
  t774 = (((((v9874 == 0) ? 0x1 : 0x0) - zext<?>(v9880)) << 0x5) | extract<7:0>((0x8 + v9850)))
  t775 = (v6995 & 0x104)
  t776 = (v9916 + v9916)
  t777 = extract<31:0>((v9831 + v9933))
  t778 = (v9935 - v9924)
  t779 = (v9935 & 0x7ff)
  t780 = extract<31:24>(v9999)
  t781 = extract<23:16>(v9999)
  t782 = extract<15:8>(v9999)
  t783 = (v9940 & 0x7ff)
  t784 = extract<31:24>(v10014)
  t785 = extract<23:16>(v10014)
  t786 = extract<15:8>(v10014)
  t787 = -(extract<15:0>(v9784))
  t788 = extract<31:0>(v10993)
  t789 = (v7210 + extract<31:0>(v10993))
  t790 = (v11374 & 0x7ff)
  t791 = extract<31:24>(v11403)
  t792 = extract<23:16>(v11403)
  t793 = extract<15:8>(v11403)
  t794 = (v9999 - 0x504)
  t795 = extract<31:24>(v11698)
  t796 = extract<23:16>(v11698)
  t797 = extract<15:8>(v11698)
  t798 = (extract<15:0>(v10014) - extract<15:0>(v9999))
  t799 = (((~(v11726) & ~(v11730)) == 1) ? 0x1 : 0x0)
  t800 = extract<31:0>(v11732)
  t801 = (v9835 >> 0xa)
  t802 = extract<31:0>((v11744 + (v11688 * 0x2)))
  t803 = extract<31:24>((v11744 + (v11688 * 0x2)))
  t804 = extract<23:16>((v11744 + (v11688 * 0x2)))
  t805 = extract<15:8>((v11744 + (v11688 * 0x2)))
  t806 = (v11751 & 0x1b1)
  t807 = extract<31:24>(v11763)
  t808 = extract<23:16>(v11763)
  t809 = extract<15:8>(v11763)
  t810 = extract<7:0>(v11763)
  t811 = (extract<31:0>(v11778) + v11374)
  t812 = extract<63:56>(v11781)
  t813 = extract<55:48>(v11781)
  t814 = extract<47:40>(v11781)
  t815 = extract<39:32>(v11781)
  t816 = extract<31:24>(v11780)
  t817 = extract<23:16>(v11780)
  t818 = extract<15:8>(v11780)
  t819 = (0x4d8 + v11780)
  t820 = (v11802 - extract<31:0>(v11732))
  t821 = (v11813 - v11763)
  t822 = (v11822 << 0xb)
  t823 = (v11833 | v10014)
  t824 = extract<63:56>(v11842)
  t825 = extract<55:48>(v11842)
  t826 = extract<47:40>(v11842)
  t827 = extract<39:32>(v11842)
  t828 = extract<31:24>(v11841)
  t829 = extract<23:16>(v11841)
  t830 = extract<15:8>(v11841)
  t831 = (v11802 & 0x7ff)
  t832 = extract<31:24>(v11917)
  t833 = extract<23:16>(v11917)
  t834 = extract<15:8>(v11917)
  t835 = (v11822 & 0x7ff)
  t836 = extract<31:24>(v11932)
  t837 = extract<23:16>(v11932)
  t838 = extract<15:8>(v11932)
  t839 = extract<63:56>(v12859)
  t840 = extract<55:48>(v12859)
  t841 = extract<47:40>(v12859)
  t842 = extract<39:32>(v12859)
  t843 = extract<31:24>(v12859)
  t844 = extract<23:16>(v12859)
  t845 = extract<15:8>(v12859)
  t846 = (v7210 + v13059)
  t847 = (v13062 & 0x7ff)
  t848 = (extract<31:0>(v13085) & v13059)
  t849 = -(extract<15:0>(v11403))
  t850 = (extract<31:0>(v13112) | v13087)
  t851 = extract<31:24>(v13127)
  t852 = extract<23:16>(v13127)
  t853 = extract<15:8>(v13127)
  t854 = (v7509 + v13127)
  t855 = (v11780 & 0x7ff)
  t856 = (extract<31:0>(v13522) & concat(v11442, v11443, v11444, v11445))
  t857 = (v11917 - 0x4d8)
  t858 = (extract<31:0>(v13549) | v13524)
  t859 = (v11698 >> 0xa)
  t860 = extract<31:0>((v13791 + (v13780 * 0x2)))
  t861 = extract<31:24>((v13791 + (v13780 * 0x2)))
  t862 = extract<23:16>((v13791 + (v13780 * 0x2)))
  t863 = extract<15:8>((v13791 + (v13780 * 0x2)))
  t864 = extract<63:56>(v13780)
  t865 = extract<55:48>(v13780)
  t866 = extract<47:40>(v13780)
  t867 = extract<39:32>(v13780)
  t868 = extract<31:24>(v13481)
  t869 = extract<23:16>(v13481)
  t870 = extract<15:8>(v13481)
  t871 = (v13798 & 0x3df)
  t872 = (extract<31:0>(v13851) & v13838)
  t873 = (extract<15:0>(v11932) - extract<15:0>(v11917))
  t874 = (extract<31:0>(v13878) | v13853)
  t875 = (v13880 + v13823)
  t876 = (v13551 + v13481)
  t877 = (v13897 - v13888)
  t878 = (v13906 << 0x16)
  t879 = (v11841 & 0x3fffff)
  t880 = (v13927 | v13915)
  t881 = (v13935 + 0x7bc00000)
  t882 = (v13945 >> (zext<32>((((((v9874 == 0) ? 0x1 : 0x0) - zext<?>(v9880)) << 0x5) | extract<7:0>((0x8 + v9850)))) & 0x1f))
  t883 = extract<31:0>((v13957 + v13964))
  t884 = (v6995 & v13956)
  t885 = (v13969 + v13969)
  t886 = (v13966 - v13977)
  t887 = (v13956 >> 0xa)
  t888 = (v14001 & v11751)
  t889 = (v13966 & 0x7ff)
  t890 = (0x104 & v13990)
  t891 = (v14029 + v14029)
  t892 = -(v14037)
  t893 = extract<31:0>((v13991 + v14047))
  t894 = (v14055 + 0x504)
  t895 = extract<31:0>((v13991 + v14067))
  t896 = (v13990 & 0x7ff)
  t897 = (v14069 & 0x7ff)
  t898 = (v14058 & 0x7ff)
  t899 = (v13956 >> 0xb)
  t900 = (v11374 + v14102)
  t901 = (extract<15:0>(v9835) - extract<15:0>(v14019))
  t902 = (v14110 + extract<31:0>(v14134))
  t903 = (v14150 & 0x7ff)
  t904 = extract<31:24>(v14161)
  t905 = extract<23:16>(v14161)
  t906 = extract<15:8>(v14161)
  t907 = (v14150 - v14009)
  t908 = (v14082 - 0x504)
  t909 = extract<31:0>(v14200)
  t910 = (extract<15:0>(v14074) - extract<15:0>(v14019))
  t911 = extract<31:0>(v14224)
  t912 = (v14176 - extract<31:0>(v14224))
  t913 = (v14074 >> 0xa)
  t914 = extract<31:0>((v14243 + (v14234 * 0x2)))
  t915 = (v14250 & 0x1b1)
  t916 = extract<31:24>(v14255)
  t917 = extract<23:16>(v14255)
  t918 = extract<15:8>(v14255)
  t919 = (v14233 & 0x7ff)
  t920 = (v14233 + extract<31:0>(v14200))
  t921 = (extract<15:0>(v14090) - extract<15:0>(v14082))
  t922 = extract<31:0>(v14308)
  t923 = (v13956 >> 0x16)
  t924 = (v14333 + v13481)
  t925 = (v13956 >> 0x15)
  t926 = (v14350 & v13798)
  t927 = (v14341 - v14358)
  t928 = extract<31:0>((v14285 + v14375))
  t929 = (v14377 & 0x7ff)
  t930 = (v14377 - v14310)
  t931 = (v14392 - v14255)
  t932 = (v14401 & 0x7ff)
  t933 = (v14401 << 0xb)
  t934 = (v14090 | v14420)
  t935 = (extract<15:0>(v11698) - extract<15:0>(v14161))
  t936 = (v14102 + extract<31:0>(v14134))
  t937 = (v14477 & 0x7ff)
  t938 = (extract<31:0>(v14500) & extract<31:0>(v14134))
  t939 = (v14502 | extract<31:0>(v14455))
  t940 = (v14510 + v14366)
  t941 = (v14284 & 0x7ff)
  t942 = (extract<31:0>(v14541) & extract<31:0>(v14200))
  t943 = (v14384 - 0x4d8)
  t944 = (extract<31:0>(v14568) | v14543)
  t945 = (extract<15:0>(v14276) - extract<15:0>(v14161))
  t946 = (v14009 + v14606)
  t947 = -(v14609)
  t948 = (v14618 & 0x7ff)
  t949 = (extract<31:0>(v14641) & v14606)
  t950 = (v14643 | extract<31:0>(v14593))
  t951 = (v14518 - v14651)
  t952 = (v14276 >> 0xa)
  t953 = extract<31:0>((v14669 + (v14660 * 0x2)))
  t954 = (v14676 & 0x3df)
  t955 = (extract<15:0>(v14412) - extract<15:0>(v14384))
  t956 = (extract<31:0>(v14726) & v14713)
  t957 = (v14728 | extract<31:0>(v14704))
  t958 = (v14736 + v14681)
  t959 = (v14659 + v14570)
  t960 = (v14753 - v14744)
  t961 = (v14762 << 0x16)
  t962 = (v14420 & 0x300000)
  t963 = (v14781 | v14771)
  t964 = (v14789 + 0x7bc00000)
  t965 = (v14799 >> 0x14)
  t966 = (v14428 & 0xfffff)
  t967 = extract<31:0>((v14838 + v14846))
  t968 = (v14848 & 0x7ff)
  t969 = (v14855 >> 0x7)
  t970 = extract<31:0>(v14838)
  t971 = (v14873 >> 0xb)
  t972 = (v14855 - 0x279)
  t973 = (v14876 + extract<31:0>(v14901))
  t974 = extract<31:0>((v14904 + v14912))
  t975 = (v14914 << 0x4)
  t976 = (v14919 | v14865)
  t977 = extract<31:0>((v14928 + v14838))
  t978 = (v14927 & v14848)
  t979 = (v14940 + v14940)
  t980 = (v14937 - v14948)
  t981 = extract<31:0>((v14899 + v14960))
  t982 = (v14968 & 0x1e)
  t983 = (v14968 << 0x9)
  t984 = (v14985 & v14968)
  t985 = extract<63:56>(v14996)
  t986 = extract<55:48>(v14996)
  t987 = extract<47:40>(v14996)
  t988 = extract<39:32>(v14996)
  t989 = extract<31:24>(v14995)
  t990 = extract<23:16>(v14995)
  t991 = extract<15:8>(v14995)
  t992 = (v14968 >> 0x1)
  t993 = (v15016 & 0x1f0)
  t994 = (v14975 >> 0x1)
  t995 = (v15032 | v15024)
  t996 = (v14914 & 0x7ff)
  t997 = (v14927 & 0x7ff)
  t998 = (v14968 & 0x7ff)
  t999 = extract<31:24>(v15066)
  t1000 = extract<23:16>(v15066)
  t1001 = extract<15:8>(v15066)
  t1002 = (v15066 >> 0xa)
  t1003 = extract<63:56>(v15084)
  t1004 = extract<55:48>(v15084)
  t1005 = extract<47:40>(v15084)
  t1006 = extract<39:32>(v15084)
  t1007 = extract<31:24>(v15083)
  t1008 = extract<23:16>(v15083)
  t1009 = extract<15:8>(v15083)
  t1010 = (v14937 + 0x279)
  t1011 = (v15102 & 0x7ff)
  t1012 = (extract<15:0>(v15058) - extract<15:0>(v15111))
  t1013 = extract<31:0>((v15136 + v14904))
  t1014 = (v15149 & 0x7ff)
  t1015 = extract<31:24>(v15154)
  t1016 = extract<23:16>(v15154)
  t1017 = extract<15:8>(v15154)
  t1018 = extract<63:56>(v15051)
  t1019 = extract<55:48>(v15051)
  t1020 = extract<47:40>(v15051)
  t1021 = extract<39:32>(v15051)
  t1022 = extract<31:24>(v15050)
  t1023 = extract<23:16>(v15050)
  t1024 = extract<15:8>(v15050)
  t1025 = (v15050 >> 0x7)
  t1026 = (v15050 - 0x202)
  t1027 = (v14903 & 0x7ff)
  t1028 = (extract<31:0>(v15230) & extract<31:0>(v14901))
  t1029 = (v15232 | extract<31:0>(v15214))
  t1030 = (v15240 + extract<31:0>(v15190))
  t1031 = extract<31:0>((v15249 + v15257))
  t1032 = (v15259 << 0x4)
  t1033 = (v15264 | v15182)
  t1034 = (v15272 + v15149)
  t1035 = (v14855 >> 0xa)
  t1036 = extract<31:0>((v15292 + (v14904 * 0x2)))
  t1037 = (v15299 + 0x404)
  t1038 = (v15050 >> 0x6)
  t1039 = (v15259 << 0x5)
  t1040 = (v15325 | v15315)
  t1041 = (v15333 & v15302)
  t1042 = (v15259 & 0x3ff)
  t1043 = (v15272 & 0x7ff)
  t1044 = extract<31:24>(v15361)
  t1045 = extract<23:16>(v15361)
  t1046 = extract<15:8>(v15361)
  t1047 = (extract<15:0>(v15066) - extract<15:0>(v15111))
  t1048 = extract<31:0>(v15393)
  t1049 = (v15083 << 0x9)
  t1050 = (v15422 | v15040)
  t1051 = (v15040 << 0xa)
  t1052 = (v14985 & 0x200)
  t1053 = (v15450 | v15440)
  t1054 = extract<31:0>((v14960 + (v15466 * 0x2)))
  t1055 = (v15468 + v15458)
  t1056 = extract<31:0>((v15459 + v14960))
  t1057 = (v15480 + 0x279)
  t1058 = (v15341 + v15395)
  t1059 = (v15282 - v15492)
  t1060 = extract<63:56>(v15504)
  t1061 = extract<55:48>(v15504)
  t1062 = extract<47:40>(v15504)
  t1063 = extract<39:32>(v15504)
  t1064 = extract<31:24>(v15503)
  t1065 = extract<23:16>(v15503)
  t1066 = extract<15:8>(v15503)
  t1067 = extract<31:0>((v15504 + v15523))
  t1068 = (v15525 & 0x7ff)
  t1069 = (v15483 & 0x7ff)
  t1070 = (extract<15:0>(v15066) - extract<15:0>(v15540))
  t1071 = (0x279 + v15471)
  t1072 = extract<31:24>(v15571)
  t1073 = extract<23:16>(v15571)
  t1074 = extract<15:8>(v15571)
  t1075 = (v15571 & 0x7ff)
  t1076 = extract<31:24>(v15587)
  t1077 = extract<23:16>(v15587)
  t1078 = extract<15:8>(v15587)
  t1079 = (extract<15:0>(v15587) - extract<15:0>(v15540))
  t1080 = extract<31:0>(v15617)
  t1081 = extract<31:24>(v15432)
  t1082 = extract<23:16>(v15432)
  t1083 = extract<15:8>(v15432)
  t1084 = (v15432 >> 0x1)
  t1085 = (v15525 & 0x1ff)
  t1086 = (extract<15:0>(v15432) - extract<15:0>(v15422))
  t1087 = (v15050 >> 0xa)
  t1088 = extract<31:0>((v15674 + (v15249 * 0x2)))
  t1089 = (v15681 + 0x234)
  t1090 = (v15351 >> 0x6)
  t1091 = (v15695 & v15684)
  t1092 = (v15351 >> 0x7)
  t1093 = (v15154 - 0x5fe)
  t1094 = (extract<31:0>(v15734) & concat(v15143, v15144, v15145, v15146))
  t1095 = (v15282 + 0x202)
  t1096 = (v15746 & 0x7ff)
  t1097 = (extract<15:0>(v15361) - extract<15:0>(v15757))
  t1098 = (extract<31:0>(v15780) | v15736)
  t1099 = (v15492 & 0x7ff)
  t1100 = (extract<31:0>(v15804) & extract<31:0>(v15393))
  t1101 = (extract<15:0>(v15532) - extract<15:0>(v15757))
  t1102 = (extract<31:0>(v15829) | v15806)
  t1103 = (v15831 + v15703)
  t1104 = (v15711 + v15248)
  t1105 = (v15848 + v15782)
  t1106 = (v15857 - v15839)
  t1107 = (0x200 & v15525)
  t1108 = (v15525 & 0x600)
  t1109 = (v15885 + extract<31:0>(v15663))
  t1110 = (v15893 << 0x9)
  t1111 = (v15904 | v15635)
  t1112 = (v15893 << 0xa)
  t1113 = (v15922 + v15432)
  t1114 = extract<31:0>((v15939 + (v15941 * 0x2)))
  t1115 = (v15943 + 0x404)
  t1116 = (v15930 & v15946)
  t1117 = (extract<31:0>(v15567) + v15503)
  t1118 = (v15965 + 0x202)
  t1119 = (v15893 & 0x3ff)
  t1120 = (v15955 + extract<31:0>(v15617))
  t1121 = (v15976 + v15912)
  t1122 = (v16004 - v15995)
  t1123 = -(v15995)
  t1124 = (v16015 & 0x7ff)
  t1125 = extract<31:24>(v16037)
  t1126 = extract<23:16>(v16037)
  t1127 = extract<15:8>(v16037)
  t1128 = (v16037 >> 0x2)
  t1129 = (v16004 & 0x7ff)
  t1130 = (extract<15:0>(v15532) - extract<15:0>(v16060))
  t1131 = (v15912 + extract<31:0>(v15963))
  t1132 = (v16085 & 0x7ff)
  t1133 = (extract<31:0>(v16110) & extract<31:0>(v16094))
  t1134 = (v16112 | extract<31:0>(v16083))
  t1135 = (v15987 >> 0x2)
  t1136 = (v15532 >> 0xa)
  t1137 = extract<31:0>((v16139 + (v15867 * 0x2)))
  t1138 = (v16146 + 0x234)
  t1139 = (0x1ff & v16149)
  t1140 = (extract<15:0>(v15987) - extract<15:0>(v15877))
  t1141 = (v15987 >> 0x1)
  t1142 = extract<31:0>(v16174)
  t1143 = (extract<31:0>(v16174) << 0x9)
  t1144 = (v16193 | v16182)
  t1145 = (v16201 & v16149)
  t1146 = (v16190 << 0x8)
  t1147 = (extract<15:0>(v16037) - extract<15:0>(v16060))
  t1148 = (v16024 & 0x7ff)
  t1149 = (extract<31:0>(v16271) & extract<31:0>(v15617))
  t1150 = (v16273 | extract<31:0>(v16242))
  t1151 = (v16281 + v16209)
  t1152 = (v16130 + v15866)
  t1153 = (v16298 + v16217)
  t1154 = (v16307 + v16120)
  t1155 = (v16316 - v16289)
  t1156 = (0x11a + v16325)
  t1157 = (0x3ff & v16336)
  t1158 = (v16336 << 0x9)
  t1159 = (v15471 + v16052)
  t1160 = (v16052 | v16355)
  t1161 = (v16372 & v15571)
  t1162 = (v16363 + 0x279)
  t1163 = (v16392 + v16355)
  t1164 = (v16382 + v16382)
  t1165 = (v16401 - v16410)
  t1166 = (v15587 >> 0xa)
  t1167 = extract<31:0>((v16435 + (v16016 * 0x2)))
  t1168 = (v16347 >> 0x1)
  t1169 = (v16447 & v16442)
  t1170 = (v16401 & 0x7ff)
  t1171 = (v16421 & 0x7ff)
  t1172 = (v16347 >> 0x2)
  t1173 = (extract<15:0>(v15587) - extract<15:0>(v16467))
  t1174 = (extract<15:0>(v16475) - extract<15:0>(v16467))
  t1175 = (v16485 + v16015)
  t1176 = (v16544 + extract<31:0>(v16508))
  t1177 = (v16553 - v16455)
  t1178 = (v16564 - extract<31:0>(v16529))
  t1179 = (v16573 & 0x7ff)
  t1180 = (v16573 << 0xb)
  t1181 = (v16475 | v16592)
  t1182 = (v16553 & 0x7ff)
  t1183 = (extract<15:0>(v16037) - extract<15:0>(v16608))
  t1184 = extract<31:0>(v16508)
  t1185 = (extract<31:0>(v16651) & extract<31:0>(v16508))
  t1186 = (v16653 | extract<31:0>(v16631))
  t1187 = extract<31:0>(v16529)
  t1188 = (extract<31:0>(v16687) & extract<31:0>(v16529))
  t1189 = (extract<15:0>(v16584) - extract<15:0>(v16608))
  t1190 = extract<63:56>(v16720)
  t1191 = extract<55:48>(v16720)
  t1192 = extract<47:40>(v16720)
  t1193 = extract<39:32>(v16720)
  t1194 = extract<31:24>(v16720)
  t1195 = extract<23:16>(v16720)
  t1196 = extract<15:8>(v16720)
  t1197 = (extract<31:0>(v16718) | v16689)
  t1198 = (v16325 + v16661)
  t1199 = (v16743 + 0x11a)
  t1200 = (v16752 - v16735)
  t1201 = (v16592 & 0x300000)
  t1202 = (v16761 << 0x16)
  t1203 = (v16772 | v16780)
  t1204 = (v16600 & 0xfffff)
  t1205 = (v16788 >> 0x14)
  t1206 = extract<31:0>((v16824 + v16832))
  t1207 = extract<31:0>((0x2 + v16835))
  t1208 = (v16834 & 0x7ff)
  t1209 = ((extract<7:0>((0x2 + v16835)) & 0x1f) - (extract<7:0>((v16824 + v16832)) & 0x1f))
  t1210 = ((extract<7:0>((0x2 + v16835)) & 0x1f) - ((extract<7:0>((0x2 + v16835)) - (0x2 * (extract<7:0>((v16824 + v16832)) & 0x2))) & 0x1f))
  t1211 = extract<31:0>((0x57a + v16824))
  t1212 = (v17097 & 0x7ff)
  t1213 = (v16834 & 0x2)
  t1214 = (v17110 + v17110)
  t1215 = extract<63:56>(v17119)
  t1216 = extract<55:48>(v17119)
  t1217 = extract<47:40>(v17119)
  t1218 = extract<39:32>(v17119)
  t1219 = extract<31:24>(v17118)
  t1220 = extract<23:16>(v17118)
  t1221 = extract<15:8>(v17118)
  t1222 = (v17097 - v17118)
  t1223 = (v17138 & 0x7ff)
  t1224 = extract<31:0>(v16824)
  t1225 = (v17155 >> 0xb)
  t1226 = extract<31:24>(v16869)
  t1227 = extract<23:16>(v16869)
  t1228 = extract<15:8>(v16869)
  t1229 = (v16869 - 0x578)
  t1230 = (v17158 + extract<31:0>(v17190))
  t1231 = (extract<15:0>(v17102) - extract<15:0>(v16869))
  t1232 = extract<31:0>(v17211)
  t1233 = (v17219 & 0x7ff)
  t1234 = (extract<15:0>(v17102) - extract<15:0>(v17147))
  t1235 = extract<31:0>(v17238)
  t1236 = (extract<31:0>(v17238) << 0xb)
  t1237 = (v17249 | v17147)
  t1238 = (v17246 & 0x7ff)
  t1239 = extract<31:0>((v17193 + v17280))
  t1240 = extract<63:56>(v17283)
  t1241 = extract<55:48>(v17283)
  t1242 = extract<47:40>(v17283)
  t1243 = extract<39:32>(v17283)
  t1244 = extract<31:24>((v17193 + v17280))
  t1245 = extract<23:16>((v17193 + v17280))
  t1246 = extract<15:8>((v17193 + v17280))
  t1247 = (0x7ff & v17282)
  t1248 = (v17296 - 0x51f)
  t1249 = (v17192 & 0x7ff)
  t1250 = (extract<31:0>(v17330) & extract<31:0>(v17190))
  t1251 = (v17332 | extract<31:0>(v17319))
  t1252 = (v17340 + extract<31:0>(v17273))
  t1253 = extract<63:56>(v17349)
  t1254 = extract<55:48>(v17349)
  t1255 = extract<47:40>(v17349)
  t1256 = extract<39:32>(v17349)
  t1257 = extract<31:24>(v17348)
  t1258 = extract<23:16>(v17348)
  t1259 = extract<15:8>(v17348)
  t1260 = (extract<15:0>(v17222) - extract<15:0>(v17296))
  t1261 = (extract<15:0>(v17222) - extract<15:0>(v17265))
  t1262 = (((((extract<7:0>((v16824 + v16832)) >> 0x5) + zext<?>(v16904)) - zext<?>(v16927)) << 0x5) | ((extract<7:0>((0x2 + v16835)) - (0x2 * (extract<7:0>((v16824 + v16832)) & 0x2))) & 0x1f))
  t1263 = (extract<31:0>(v17402) << 0x16)
  t1264 = (v17257 & 0x3fffff)
  t1265 = (v17420 - extract<31:0>(v17428))
  t1266 = (v17430 + v17410)
  t1267 = extract<31:0>(v17428)
  t1268 = extract<31:24>(v17428)
  t1269 = extract<23:16>(v17428)
  t1270 = extract<15:8>(v17428)
  t1271 = extract<7:0>(v17428)
  t1272 = extract<63:56>(v19600)
  t1273 = extract<55:48>(v19600)
  t1274 = extract<47:40>(v19600)
  t1275 = extract<39:32>(v19600)
  t1276 = extract<31:24>(v19600)
  t1277 = extract<23:16>(v19600)
  t1278 = extract<15:8>(v19600)
  t1279 = extract<63:56>(v19786)
  t1280 = extract<55:48>(v19786)
  t1281 = extract<47:40>(v19786)
  t1282 = extract<39:32>(v19786)
  t1283 = extract<31:24>(v19786)
  t1284 = extract<23:16>(v19786)
  t1285 = extract<15:8>(v19786)
  t1286 = (v17282 << 0xb)
  t1287 = (v19940 + v16869)
  t1288 = (v19948 & 0x3fffff)
  t1289 = (v17348 << 0x16)
  t1290 = (v19959 + v19969)
  t1291 = (v19977 + 0x85000000)
  t1292 = (v19995 - 0x2)
  t1293 = (v19995 - v20005)
  t1294 = (extract<31:0>(v20028) - zext<?>(v20032))
  t1295 = extract<63:56>(v20438)
  t1296 = extract<55:48>(v20438)
  t1297 = extract<47:40>(v20438)
  t1298 = extract<39:32>(v20438)
  t1299 = extract<31:24>(v20438)
  t1300 = extract<23:16>(v20438)
  t1301 = extract<15:8>(v20438)
  t1302 = extract<63:56>(v21115)
  t1303 = extract<55:48>(v21115)
  t1304 = extract<47:40>(v21115)
  t1305 = extract<39:32>(v21115)
  t1306 = extract<31:24>(v21115)
  t1307 = extract<23:16>(v21115)
  t1308 = extract<15:8>(v21115)
  t1309 = extract<63:56>(v21128)
  t1310 = extract<55:48>(v21128)
  t1311 = extract<47:40>(v21128)
  t1312 = extract<39:32>(v21128)
  t1313 = extract<31:24>(v21128)
  t1314 = extract<23:16>(v21128)
  t1315 = extract<15:8>(v21128)
  t1316 = extract<63:56>(v20131)
  t1317 = extract<55:48>(v20131)
  t1318 = extract<47:40>(v20131)
  t1319 = extract<39:32>(v20131)
  t1320 = extract<31:24>(v20131)
  t1321 = extract<23:16>(v20131)
  t1322 = extract<15:8>(v20131)
  t1323 = extract<63:56>(v21178)
  t1324 = extract<55:48>(v21178)
  t1325 = extract<47:40>(v21178)
  t1326 = extract<39:32>(v21178)
  t1327 = extract<31:24>(v21178)
  t1328 = extract<23:16>(v21178)
  t1329 = extract<15:8>(v21178)
  t1330 = extract<63:56>(v20503)
  t1331 = extract<55:48>(v20503)
  t1332 = extract<47:40>(v20503)
  t1333 = extract<39:32>(v20503)
  t1334 = extract<31:24>(v20503)
  t1335 = extract<23:16>(v20503)
  t1336 = extract<15:8>(v20503)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181319835: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ed1571: mov rbp, rsp
    rbp = v2770;

    // 0x180ed157b: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180ed1580: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180ed158f: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180ed162c: sub rax, rcx
    rax = v2974;

    // 0x180ed1639: add r14, rcx
    r14 = v2996;

    // 0x180ed163c: add r14, rax
    r14 = v3004;

    // 0x180ed1706: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x180ed1754: add rax, rsi
    rax = v3305;

    // 0x180ed1764: mov r15, r10
    r15 = v2807;

    // 0x180ed176e: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180ed1776: sub rcx, rdx
    rcx = t1;

    // 0x180ed178a: add rsi, rcx
    rsi = t2;

    // 0x180ed178d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2898;

    // 0x180ed1791: mov rcx, qword ptr [rbp - 8]
    rcx = v3039;

    // 0x180ed17a1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3104;

    // 0x180ed17ad: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3142;

    // 0x180ed17cc: imul rax, qword ptr [rbp - 0x160]
    rax = v3317;

    // 0x180ed17d4: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2794;

    // 0x180ed17db: mov rcx, r8
    rcx = v3469;

    // 0x180ed17de: mov r10, r11
    r10 = v2964;

    // 0x180ed1800: add rsi, rdx
    rsi = v3347;

    // 0x180ed1814: mov rax, r8
    rax = v3469;

    // 0x180ed181a: mov rbx, rax
    rbx = v3552;

    // 0x180ed1821: mov rsi, r8
    rsi = v3469;

    // 0x180ed182c: mov r9, r8
    r9 = v3469;

    // 0x180ed1838: mov r11, rsi
    r11 = v3574;

    // 0x180ed1849: add rax, rcx
    rax = v3630;

    // 0x180ed1850: mov r8, rdi
    r8 = v3378;

    // 0x180ed1877: mov rsi, rcx
    rsi = v3689;

    // 0x180ed1880: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x180ed188b: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180ed1897: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180ed18a3: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180ed18af: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180ed18cd: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180ed18dc: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180ed18fa: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180ed1952: add rsi, rcx
    rsi = v3907;

    // 0x180ed1955: mov rcx, qword ptr [rbp - 8]
    rcx = v3382;

    // 0x180ed19de: mov r10, r8
    r10 = v4109;

    // 0x180ed1b0f: mov r9, rsi
    r9 = v4589;

    // 0x180ed1b7f: mov rax, qword ptr [rbp - 0x120]
    rax = v4378;

    // 0x180ed1b8f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2794;

    // 0x180ed1bab: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3574;

    // 0x180ed1bc0: add rsi, rcx
    rsi = v4850;

    // 0x180ed1bc3: mov rdi, rsi
    rdi = v4858;

    // 0x180ed1bf7: add rax, rsi
    rax = v4895;

    // 0x180ed1bfa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3403;

    // 0x180ed1c05: mov rsi, rax
    rsi = v4910;

    // 0x180ed1c22: mov r10, r8
    r10 = v4920;

    // 0x180ed1c37: mov r11, rsi
    r11 = v4924;

    // 0x180ed1c7b: mov r8, rdi
    r8 = v5089;

    // 0x180ed1ce4: mov rcx, r8
    rcx = v5270;

    // 0x180ed1d47: mov rdx, r10
    rdx = v4976;

    // 0x180ed1d5f: mov r13, qword ptr [rbp - 0x40]
    r13 = v4998;

    // 0x180ed1d63: mov r10, r13
    r10 = v5490;

    // 0x180ed1d7c: mov rcx, r13
    rcx = v5490;

    // 0x180ed1d98: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5138;

    // 0x180ed1e47: mov rax, qword ptr [rbp - 0x118]
    rax = v5416;

    // 0x180ed1e57: mov rax, qword ptr [rbp - 0xb0]
    rax = v2794;

    // 0x180ed1e73: mov rax, qword ptr [rbp - 0x18]
    rax = v3574;

    // 0x180ed1e88: add rdx, rax
    rdx = v5947;

    // 0x180ed1e8b: mov rax, qword ptr [rbp - 0x48]
    rax = v3420;

    // 0x180ed1e92: mov rax, qword ptr [rbp - 0x20]
    rax = v3435;

    // 0x180ed1e99: mov rcx, rax
    rcx = v5969;

    // 0x180ed1eab: mov r15, rcx
    r15 = v5971;

    // 0x180ed1ed1: mov rdi, rsi
    rdi = v5965;

    // 0x180ed1f10: mov rdx, rcx
    rdx = v6143;

    // 0x180ed1fc2: mov rsi, r15
    rsi = v5997;

    // 0x180ed1fd5: mov r15, qword ptr [rbp - 8]
    r15 = v5965;

    // 0x180ed201a: mov rax, qword ptr [rbp - 0x20]
    rax = v6176;

    // 0x180ed205c: mov rdi, rax
    rdi = v6688;

    // 0x180ed2098: mov r8, qword ptr [rbp - 0x140]
    r8 = v2807;

    // 0x180ed20a2: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3239;

    // 0x180ed20d5: add rcx, rdx
    rcx = v6836;

    // 0x180ed20e2: mov rax, qword ptr [rbp - 0x110]
    rax = v6426;

    // 0x180ed20f7: imul rcx, qword ptr [rbp - 0x160]
    rcx = v6848;

    // 0x180ed20ff: mov rsi, rcx
    rsi = v6896;

    // 0x180ed2109: mov rax, qword ptr [rbp - 0xb0]
    rax = v2794;

    // 0x180ed2125: mov rax, qword ptr [rbp - 0x18]
    rax = v3574;

    // 0x180ed213a: add rcx, rax
    rcx = v6953;

    // 0x180ed213d: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3347;

    // 0x180ed2144: shr rdx, 2
    rdx = t3;

    // 0x180ed2155: imul edx, eax
    rdx = t4;

    // 0x180ed2158: mov rax, qword ptr [rbp - 0xc0]
    rax = v3450;

    // 0x180ed2168: lea r8d, [rdi + rdx]
    r8 = t4;

    // 0x180ed216c: mov r11, rdx
    r11 = v6996;

    // 0x180ed216f: mov edx, r8d
    rdx = t4;

    // 0x180ed2172: sub r8d, eax
    r8 = t4;

    // 0x180ed218f: and edx, eax
    rdx = t5;

    // 0x180ed2191: mov eax, r8d
    rax = t4;

    // 0x180ed2194: and eax, 0x1c2
    rax = t6;

    // 0x180ed2199: add eax, eax
    rax = t7;

    // 0x180ed219b: neg eax
    rax = t8;

    // 0x180ed219d: lea esi, [r8 + rax]
    rsi = t9;

    // 0x180ed21a1: add esi, 0x5c2
    rsi = t10;

    // 0x180ed21ad: lea ecx, [r8 + r13]
    rcx = t11;

    // 0x180ed21b6: and r8d, eax
    r8 = t12;

    // 0x180ed21b9: and ecx, eax
    rcx = t13;

    // 0x180ed21bb: and esi, eax
    rsi = t14;

    // 0x180ed21bd: mov r9, rdi
    r9 = v7002;

    // 0x180ed21c9: mov r14, rdi
    r14 = v7161;

    // 0x180ed21df: mov edi, r11d
    rdi = t4;

    // 0x180ed21e2: shr edi, 0xb
    rdi = t15;

    // 0x180ed21f7: mov r9d, r11d
    r9 = t4;

    // 0x180ed21fa: shr r9d, 0xa
    r9 = t16;

    // 0x180ed220f: seta r15b
    r15 = t17;

    // 0x180ed2225: lea edx, [r14 + rdi]
    rdx = t15;

    // 0x180ed2229: add edx, r15d
    rdx = t18;

    // 0x180ed222c: mov edi, edx
    rdi = t18;

    // 0x180ed222e: and edi, eax
    rdi = t19;

    // 0x180ed2236: sub edx, r10d
    rdx = t18;

    // 0x180ed2239: sub edx, r9d
    rdx = t18;

    // 0x180ed223c: mov r14d, edx
    r14 = t18;

    // 0x180ed223f: and r14d, eax
    r14 = t20;

    // 0x180ed2248: setb r12b
    r12 = t21;

    // 0x180ed224c: shr r8d, 0xa
    r8 = t22;

    // 0x180ed2250: lea r13d, [r8 + rdx*2]
    r13 = t23;

    // 0x180ed2254: mov r11d, edx
    r11 = t18;

    // 0x180ed2257: add r11d, r12d
    r11 = t24;

    // 0x180ed225a: and r13d, 0x355
    r13 = t25;

    // 0x180ed2266: seta al
    rax = t26;

    // 0x180ed2274: lea edi, [r11 + rcx]
    rdi = t27;

    // 0x180ed227e: sub edi, eax
    rdi = t28;

    // 0x180ed2280: sub edi, r13d
    rdi = t29;

    // 0x180ed2283: mov ebx, edi
    rbx = t29;

    // 0x180ed2285: shl edi, 0xb
    rdi = t30;

    // 0x180ed2288: or edi, esi
    rdi = t31;

    // 0x180ed228a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7002;

    // 0x180ed2299: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7023;

    // 0x180ed229d: mov r8d, ecx
    r8 = t4;

    // 0x180ed22a0: shr r8d, 0x16
    r8 = t32;

    // 0x180ed22b6: mov eax, ecx
    rax = t4;

    // 0x180ed22b8: shr eax, 0x15
    rax = t33;

    // 0x180ed22c3: lea edx, [r9 + r8]
    rdx = t32;

    // 0x180ed22c7: sub edx, esi
    rdx = t32;

    // 0x180ed22c9: mov r9d, dword ptr [rbp - 0x100]
    r9 = t27;

    // 0x180ed22d5: and r9d, eax
    r9 = t34;

    // 0x180ed22d8: and ebx, eax
    rbx = t35;

    // 0x180ed22dc: mov r8d, dword ptr [rbp - 0x190]
    r8 = t19;

    // 0x180ed22eb: seta al
    rax = t36;

    // 0x180ed22ee: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7211;

    // 0x180ed22f2: lea ecx, [r15 + rsi]
    rcx = t37;

    // 0x180ed22fe: sete sil
    rsi = t38;

    // 0x180ed2302: and esi, r15d
    rsi = t39;

    // 0x180ed2305: or esi, eax
    rsi = t40;

    // 0x180ed2307: add esi, edx
    rsi = t41;

    // 0x180ed2313: setb al
    rax = t42;

    // 0x180ed231f: sete cl
    rcx = t43;

    // 0x180ed2322: and ecx, r12d
    rcx = t44;

    // 0x180ed2325: or ecx, eax
    rcx = t45;

    // 0x180ed234e: sub esi, edx
    rsi = t41;

    // 0x180ed2350: shr r14d, 0xa
    r14 = t46;

    // 0x180ed2354: lea eax, [r14 + rsi*2]
    rax = t47;

    // 0x180ed2358: and eax, 0x265
    rax = t48;

    // 0x180ed2363: seta dl
    rdx = t49;

    // 0x180ed2366: mov r8d, dword ptr [rbp - 0x198]
    r8 = t50;

    // 0x180ed236d: add r13d, r8d
    r13 = t51;

    // 0x180ed2370: neg r13d
    r13 = t52;

    // 0x180ed237c: sete bl
    rbx = t53;

    // 0x180ed237f: and ebx, r8d
    rbx = t54;

    // 0x180ed2382: or ebx, edx
    rbx = t55;

    // 0x180ed2384: add ebx, eax
    rbx = t56;

    // 0x180ed2386: add esi, ecx
    rsi = t57;

    // 0x180ed2388: sub esi, ebx
    rsi = t58;

    // 0x180ed238a: shl esi, 0x16
    rsi = t59;

    // 0x180ed2392: and edi, eax
    rdi = t60;

    // 0x180ed2394: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v3347;

    // 0x180ed239b: sub edi, r10d
    rdi = t61;

    // 0x180ed239e: lea r14d, [rsi + rdi]
    r14 = t62;

    // 0x180ed23a2: add r14d, 0xcc800000
    r14 = t63;

    // 0x180ed23a9: mov rax, qword ptr [rbp - 0x288]
    rax = v3224;

    // 0x180ed23c4: mov r11, qword ptr [rbp - 0x140]
    r11 = v2807;

    // 0x180ed23d1: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2794;

    // 0x180ed23e5: mov r9, rcx
    r9 = v7977;

    // 0x180ed23e8: mov rbx, rcx
    rbx = v7977;

    // 0x180ed23eb: xor r9, r8
    r9 = v7979;

    // 0x180ed23f2: mov rcx, r9
    rcx = v7992;

    // 0x180ed23f9: mov rdx, r9
    rdx = v7992;

    // 0x180ed2421: mov r8, rbx
    r8 = v7983;

    // 0x180ed2424: xor r8, rdi
    r8 = v8042;

    // 0x180ed242b: mov rcx, r8
    rcx = v8053;

    // 0x180ed2432: mov r9, r8
    r9 = v8053;

    // 0x180ed2443: mov r13, qword ptr [rbp - 0x70]
    r13 = v2898;

    // 0x180ed244b: add r14d, r10d
    r14 = t64;

    // 0x180ed2455: mov r14, r10
    r14 = v7921;

    // 0x180ed245b: mov r10, r9
    r10 = v8089;

    // 0x180ed2481: mov r8, rbx
    r8 = v7983;

    // 0x180ed248b: xor r8, rdx
    r8 = v8155;

    // 0x180ed2492: mov rcx, r8
    rcx = v8177;

    // 0x180ed2499: mov r9, r8
    r9 = v8177;

    // 0x180ed24cf: or rcx, rdi
    rcx = v8135;

    // 0x180ed24df: mov r8, rbx
    r8 = v7983;

    // 0x180ed24e2: xor r8, rdi
    r8 = v8280;

    // 0x180ed24e9: mov rcx, r8
    rcx = v8291;

    // 0x180ed24f0: mov r9, r8
    r9 = v8291;

    // 0x180ed2528: mov r8, rcx
    r8 = v8372;

    // 0x180ed253f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3239;

    // 0x180ed2561: add rcx, rdi
    rcx = v8421;

    // 0x180ed2564: imul rsi, r8
    rsi = v8023;

    // 0x180ed2568: mov rdx, r15
    rdx = v7946;

    // 0x180ed2585: mov rsi, qword ptr [rbp - 0x160]
    rsi = v2928;

    // 0x180ed258c: imul rax, rsi
    rax = v8476;

    // 0x180ed2590: mov r10, rax
    r10 = v8486;

    // 0x180ed259a: mov r9, r12
    r9 = v7975;

    // 0x180ed25b3: mov r12, qword ptr [rbp - 0x18]
    r12 = v3574;

    // 0x180ed25c4: add rcx, rax
    rcx = v8543;

    // 0x180ed25c7: mov rbx, rcx
    rbx = v8551;

    // 0x180ed25d7: mov rcx, r14
    rcx = v8115;

    // 0x180ed25da: sub rcx, rax
    rcx = t65;

    // 0x180ed25e7: add rdx, rcx
    rdx = t66;

    // 0x180ed25ea: imul rdx, rsi
    rdx = v8582;

    // 0x180ed25fe: sub rcx, rdx
    rcx = t67;

    // 0x180ed260b: add rsi, rcx
    rsi = t68;

    // 0x180ed260e: add rdx, rax
    rdx = t69;

    // 0x180ed261b: add rcx, rdx
    rcx = t70;

    // 0x180ed2622: add rcx, rsi
    rcx = v8639;

    // 0x180ed2645: mov rcx, r12
    rcx = v8524;

    // 0x180ed2659: add rax, rcx
    rax = v8729;

    // 0x180ed2663: mov rsi, qword ptr [rbp - 8]
    rsi = v5965;

    // 0x180ed2669: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3927;

    // 0x180ed2682: mov r9, rcx
    r9 = v8760;

    // 0x180ed2685: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4976;

    // 0x180ed268c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5997;

    // 0x180ed26ba: mov r14, qword ptr [rbp - 0x188]
    r14 = v3925;

    // 0x180ed26cb: mov r15, qword ptr [rbp - 0x58]
    r15 = v7002;

    // 0x180ed26f4: mov r11, qword ptr [rbp - 0x78]
    r11 = v7023;

    // 0x180ed26f8: mov r8d, r11d
    r8 = t4;

    // 0x180ed26fb: sub r8d, edx
    r8 = t4;

    // 0x180ed26fe: mov r12, qword ptr [rbp - 0x40]
    r12 = v4998;

    // 0x180ed2702: add r8d, r12d
    r8 = t4;

    // 0x180ed2705: sub r8d, eax
    r8 = t4;

    // 0x180ed2708: add r8d, ebx
    r8 = t4;

    // 0x180ed2728: sub r8d, r10d
    r8 = t4;

    // 0x180ed2731: mov r10, r15
    r10 = v8885;

    // 0x180ed273d: sub r8d, edi
    r8 = t4;

    // 0x180ed2759: sub r8d, edx
    r8 = t4;

    // 0x180ed2769: mov esi, r8d
    rsi = t4;

    // 0x180ed276c: sub r8d, ebx
    r8 = t4;

    // 0x180ed277d: mov rax, r10
    rax = v9084;

    // 0x180ed27bd: mov rcx, qword ptr [rbp - 8]
    rcx = v5965;

    // 0x180ed27cd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5997;

    // 0x180ed2805: mov rax, r11
    rax = v8958;

    // 0x180ed2808: shr eax, 0x1f
    rax = t71;

    // 0x180ed281c: add al, r9b
    rax = t72;

    // 0x180ed281f: add al, r12b
    rax = t72;

    // 0x180ed2822: sub al, dl
    rax = t72;

    // 0x180ed2824: sub al, dil
    rax = t72;

    // 0x180ed2827: sub al, r10b
    rax = t72;

    // 0x180ed282a: sub al, r14b
    rax = t72;

    // 0x180ed282f: sub al, bl
    rax = t72;

    // 0x180ed2831: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8737;

    // 0x180ed2851: mov r14, qword ptr [rbp - 0x138]
    r14 = v8828;

    // 0x180ed2865: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v8905;

    // 0x180ed2879: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9012;

    // 0x180ed2889: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9071;

    // 0x180ed2899: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9142;

    // 0x180ed28a9: and esi, edx
    rsi = t73;

    // 0x180ed28c5: mov rdi, qword ptr [rbp - 0x190]
    rdi = v9207;

    // 0x180ed28cc: mov ecx, edi
    rcx = t4;

    // 0x180ed28ce: and ecx, edx
    rcx = t74;

    // 0x180ed28d6: and al, 0x17
    rax = t75;

    // 0x180ed28d8: lea edx, [rax + 8]
    rdx = t76;

    // 0x180ed28db: add al, 7
    rax = t77;

    // 0x180ed28df: setne cl
    rcx = t78;

    // 0x180ed28e4: sbb cl, 0
    rcx = t79;

    // 0x180ed28e7: shl cl, 5
    rcx = t80;

    // 0x180ed28ea: or cl, dl
    rcx = t81;

    // 0x180ed28f7: mov edx, edi
    rdx = t4;

    // 0x180ed28f9: and edx, ecx
    rdx = t82;

    // 0x180ed28fb: add edx, edx
    rdx = t83;

    // 0x180ed2902: lea eax, [rdi + rcx]
    rax = t84;

    // 0x180ed2905: mov esi, eax
    rsi = t84;

    // 0x180ed2907: sub eax, edx
    rax = t85;

    // 0x180ed2909: mov ecx, eax
    rcx = t85;

    // 0x180ed290b: mov rdi, qword ptr [rbp - 0x238]
    rdi = v6143;

    // 0x180ed2912: mov rax, qword ptr [rbp - 0x28]
    rax = v5089;

    // 0x180ed2938: and esi, eax
    rsi = t86;

    // 0x180ed2940: and ecx, eax
    rcx = t87;

    // 0x180ed2948: mov r11, qword ptr [rbp - 0x240]
    r11 = v7161;

    // 0x180ed2963: mov rcx, rax
    rcx = v10066;

    // 0x180ed2978: mov rdx, r14
    rdx = v9666;

    // 0x180ed299c: mov r8, r9
    r8 = v9684;

    // 0x180ed29a9: mov r14, rdx
    r14 = v10171;

    // 0x180ed29ac: mov r9, qword ptr [rbp - 0x178]
    r9 = v4109;

    // 0x180ed29b7: mov rdi, rcx
    rdi = v10068;

    // 0x180ed2a32: mov rbx, qword ptr [rbp - 0x1d0]
    rbx = v6266;

    // 0x180ed2a4b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10158;

    // 0x180ed2a8d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9734;

    // 0x180ed2aab: mov r12, qword ptr [rbp - 0x28]
    r12 = v5089;

    // 0x180ed2ab5: mov r9, qword ptr [rbp - 0x10]
    r9 = v9702;

    // 0x180ed2adf: mov r8, r11
    r8 = v10247;

    // 0x180ed2aef: mov r11, qword ptr [rbp - 8]
    r11 = v10331;

    // 0x180ed2af3: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v10427;

    // 0x180ed2b52: mov r10, qword ptr [rbp - 0xa0]
    r10 = v9766;

    // 0x180ed2b72: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9734;

    // 0x180ed2b88: mov r9, qword ptr [rbp - 0x40]
    r9 = v10158;

    // 0x180ed2b9f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10535;

    // 0x180ed2ba3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10679;

    // 0x180ed2be0: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v9813;

    // 0x180ed2bee: seta al
    rax = t88;

    // 0x180ed2c09: mov rbx, r10
    rbx = v10781;

    // 0x180ed2c0f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v10068;

    // 0x180ed2c2a: mov r13, qword ptr [rbp - 0xe0]
    r13 = v10247;

    // 0x180ed2c3e: mov r9, qword ptr [rbp - 0xd0]
    r9 = v10427;

    // 0x180ed2c57: mov r12, qword ptr [rbp - 0x170]
    r12 = v10791;

    // 0x180ed2c72: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5138;

    // 0x180ed2c76: mov r14, qword ptr [rbp - 0x80]
    r14 = v7211;

    // 0x180ed2c7a: add r14d, ebx
    r14 = t15;

    // 0x180ed2c7d: add r15d, r14d
    r15 = t15;

    // 0x180ed2ca7: add r15d, esi
    r15 = t15;

    // 0x180ed2caa: add r15d, dword ptr [rbp - 0x68]
    r15 = t15;

    // 0x180ed2cb4: sub r15d, edi
    r15 = t15;

    // 0x180ed2cba: add r15d, ebx
    r15 = t15;

    // 0x180ed2cbd: mov r8, qword ptr [rbp - 0x40]
    r8 = v10158;

    // 0x180ed2cc1: sub r15d, r8d
    r15 = t15;

    // 0x180ed2cc4: sub r15d, r13d
    r15 = t15;

    // 0x180ed2cc7: add r15d, eax
    r15 = t15;

    // 0x180ed2cca: mov rsi, qword ptr [rbp - 8]
    rsi = v10331;

    // 0x180ed2cce: sub r15d, esi
    r15 = t15;

    // 0x180ed2cd1: sub r15d, r9d
    r15 = t15;

    // 0x180ed2cd4: add r15d, ecx
    r15 = t15;

    // 0x180ed2cd7: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10535;

    // 0x180ed2cdb: sub r15d, edx
    r15 = t15;

    // 0x180ed2cde: sub r15d, dword ptr [rbp - 0x10]
    r15 = t15;

    // 0x180ed2ce8: add r15d, ecx
    r15 = t15;

    // 0x180ed2ceb: sub r15d, r12d
    r15 = t15;

    // 0x180ed2cee: mov r13, qword ptr [rbp - 0x148]
    r13 = v10909;

    // 0x180ed2cf5: sub r15d, r13d
    r15 = t15;

    // 0x180ed2cf8: add r15d, dword ptr [rbp - 0x98]
    r15 = t89;

    // 0x180ed2d06: sub r15d, r9d
    r15 = t89;

    // 0x180ed2d09: sub r15d, dword ptr [rbp - 0x18]
    r15 = t89;

    // 0x180ed2d0d: mov eax, r15d
    rax = t89;

    // 0x180ed2d10: and eax, r14d
    rax = t90;

    // 0x180ed2d28: setb al
    rax = t91;

    // 0x180ed2d34: mov r14d, dword ptr [rbp - 0x188]
    r14 = t74;

    // 0x180ed2d82: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9813;

    // 0x180ed2dc6: sub r15d, ecx
    r15 = t89;

    // 0x180ed2dc9: mov eax, r15d
    rax = t89;

    // 0x180ed2dcc: and eax, edx
    rax = t92;

    // 0x180ed2ddc: mov edx, dword ptr [rbp - 0x1a8]
    rdx = t87;

    // 0x180ed2de9: seta al
    rax = t93;

    // 0x180ed2df2: mov esi, r14d
    rsi = t74;

    // 0x180ed2df5: shr esi, 0xa
    rsi = t94;

    // 0x180ed2df8: lea edi, [rsi + r15*2]
    rdi = t95;

    // 0x180ed2e07: and edi, esi
    rdi = t96;

    // 0x180ed2e0f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v11435;

    // 0x180ed2e16: add ecx, r15d
    rcx = t97;

    // 0x180ed2e25: add esi, ecx
    rsi = t98;

    // 0x180ed2e27: mov ecx, esi
    rcx = t98;

    // 0x180ed2e29: sub esi, eax
    rsi = t99;

    // 0x180ed2e2b: sub esi, edi
    rsi = t100;

    // 0x180ed2e2d: mov eax, esi
    rax = t100;

    // 0x180ed2e2f: shl esi, 0xb
    rsi = t101;

    // 0x180ed2e32: or esi, edx
    rsi = t102;

    // 0x180ed2e49: mov r13, qword ptr [rbp - 0x2b8]
    r13 = v4440;

    // 0x180ed2e57: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v4409;

    // 0x180ed2e67: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7487;

    // 0x180ed2e6b: mov r12, qword ptr [rbp - 0x150]
    r12 = v6459;

    // 0x180ed2e77: and ecx, r10d
    rcx = t103;

    // 0x180ed2e80: and eax, r10d
    rax = t104;

    // 0x180ed2ead: mov r9, qword ptr [rbp - 0x238]
    r9 = v6143;

    // 0x180ed2eb4: mov rax, qword ptr [rbp - 0x90]
    rax = v10068;

    // 0x180ed2ed1: mov r10, rcx
    r10 = v12024;

    // 0x180ed2ef0: mov rcx, qword ptr [rbp - 0x2b0]
    rcx = v10226;

    // 0x180ed2f10: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v10272;

    // 0x180ed2f71: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v10476;

    // 0x180ed2f9b: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v10406;

    // 0x180ed2fd0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10658;

    // 0x180ed2fed: mov rdi, qword ptr [rbp - 0x2a8]
    rdi = v10730;

    // 0x180ed3015: mov rax, rsi
    rax = v12257;

    // 0x180ed3038: mov rsi, qword ptr [rbp - 0x240]
    rsi = v7161;

    // 0x180ed3053: mov rax, qword ptr [rbp - 0x180]
    rax = v10958;

    // 0x180ed3099: mov rax, rdi
    rax = v12409;

    // 0x180ed309f: mov rcx, r13
    rcx = v12191;

    // 0x180ed3120: mov rcx, qword ptr [rbp - 0x308]
    rcx = v3491;

    // 0x180ed3127: mov rdx, qword ptr [rbp - 0x300]
    rdx = v3510;

    // 0x180ed312e: mov rsi, qword ptr [rbp - 0x2f8]
    rsi = v3529;

    // 0x180ed3153: mov rax, qword ptr [rbp - 0x250]
    rax = v6481;

    // 0x180ed316c: mov rcx, qword ptr [rbp - 0x180]
    rcx = v10958;

    // 0x180ed31a9: mov rax, qword ptr [rbp - 0x80]
    rax = v7211;

    // 0x180ed31ad: mov edx, dword ptr [rbp - 0x98]
    rdx = t105;

    // 0x180ed31b3: add eax, edx
    rax = t106;

    // 0x180ed31bc: sete cl
    rcx = t107;

    // 0x180ed31bf: and ecx, edx
    rcx = t108;

    // 0x180ed31c3: mov rax, qword ptr [rbp - 0xe0]
    rax = v11655;

    // 0x180ed31d1: seta dil
    rdi = t109;

    // 0x180ed31d5: mov rdx, qword ptr [rbp - 0x310]
    rdx = v3646;

    // 0x180ed31ed: or edi, ecx
    rdi = t110;

    // 0x180ed3218: mov rcx, qword ptr [rbp - 0x100]
    rcx = v11220;

    // 0x180ed3222: mov rdx, qword ptr [rbp - 0x48]
    rdx = v11947;

    // 0x180ed3226: mov r11, qword ptr [rbp - 0x10]
    r11 = v12024;

    // 0x180ed3284: mov rcx, qword ptr [rbp - 0x158]
    rcx = v7510;

    // 0x180ed328b: add ecx, dword ptr [rbp - 0x258]
    rcx = t32;

    // 0x180ed3291: add ecx, edx
    rcx = t32;

    // 0x180ed3293: add ecx, r11d
    rcx = t32;

    // 0x180ed3296: add ecx, r14d
    rcx = t32;

    // 0x180ed3299: sub ecx, dword ptr [rbp - 0x68]
    rcx = t32;

    // 0x180ed329c: add ecx, edi
    rcx = t32;

    // 0x180ed329e: sub ecx, r10d
    rcx = t32;

    // 0x180ed32a1: sub ecx, r8d
    rcx = t32;

    // 0x180ed32a4: add ecx, eax
    rcx = t32;

    // 0x180ed32ad: sub ecx, r10d
    rcx = t32;

    // 0x180ed32b0: sub ecx, ebx
    rcx = t32;

    // 0x180ed32b2: add ecx, esi
    rcx = t32;

    // 0x180ed32b8: sub ecx, r14d
    rcx = t32;

    // 0x180ed32bb: sub ecx, r9d
    rcx = t32;

    // 0x180ed32c4: add ecx, ebx
    rcx = t32;

    // 0x180ed32ca: sub ecx, r9d
    rcx = t32;

    // 0x180ed32d1: sub ecx, r8d
    rcx = t32;

    // 0x180ed32d4: add ecx, dword ptr [rbp - 0x80]
    rcx = t111;

    // 0x180ed32d7: sub ecx, r13d
    rcx = t111;

    // 0x180ed32da: sub ecx, r12d
    rcx = t111;

    // 0x180ed32dd: mov rsi, rcx
    rsi = v13498;

    // 0x180ed32ec: sete al
    rax = t112;

    // 0x180ed32ef: and eax, dword ptr [rbp - 0xf0]
    rax = t113;

    // 0x180ed3302: setb dl
    rdx = t114;

    // 0x180ed3305: or edx, eax
    rdx = t115;

    // 0x180ed3309: mov r11d, dword ptr [rbp - 0xf8]
    r11 = t92;

    // 0x180ed3332: sub esi, eax
    rsi = t111;

    // 0x180ed3334: mov rax, qword ptr [rbp - 0x48]
    rax = v11947;

    // 0x180ed3375: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v11655;

    // 0x180ed3388: sub esi, eax
    rsi = t111;

    // 0x180ed338a: mov eax, r11d
    rax = t92;

    // 0x180ed338d: shr eax, 0xa
    rax = t116;

    // 0x180ed3390: lea eax, [rax + rsi*2]
    rax = t117;

    // 0x180ed3396: mov r8, rsi
    r8 = v13780;

    // 0x180ed33a5: and eax, ecx
    rax = t118;

    // 0x180ed33a9: mov esi, dword ptr [rbp - 0x130]
    rsi = t119;

    // 0x180ed33af: mov edi, dword ptr [rbp - 0x12c]
    rdi = t96;

    // 0x180ed33b5: add di, si
    rdi = t120;

    // 0x180ed33b8: sete cl
    rcx = t121;

    // 0x180ed33bb: and ecx, esi
    rcx = t122;

    // 0x180ed33bf: mov edi, dword ptr [rbp - 0x1d8]
    rdi = t104;

    // 0x180ed33cc: seta sil
    rsi = t123;

    // 0x180ed33d0: or esi, ecx
    rsi = t124;

    // 0x180ed33d2: add esi, eax
    rsi = t125;

    // 0x180ed33d4: add edx, r8d
    rdx = t126;

    // 0x180ed33d7: sub edx, esi
    rdx = t127;

    // 0x180ed33d9: shl edx, 0x16
    rdx = t128;

    // 0x180ed33e1: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v11842;

    // 0x180ed33e8: and r11d, eax
    r11 = t129;

    // 0x180ed33eb: or r11d, edx
    r11 = t130;

    // 0x180ed33f3: add r11d, eax
    r11 = t131;

    // 0x180ed33f6: mov cl, byte ptr [rbp - 0x128]
    rcx = t132;

    // 0x180ed33fc: shr r11d, cl
    r11 = t133;

    // 0x180ed33ff: mov rax, qword ptr [rbp - 0x190]
    rax = v9207;

    // 0x180ed3406: lea edi, [r11 + rax]
    rdi = t134;

    // 0x180ed340a: and eax, r11d
    rax = t135;

    // 0x180ed340d: add eax, eax
    rax = t136;

    // 0x180ed340f: mov rcx, rax
    rcx = v13978;

    // 0x180ed3412: mov eax, edi
    rax = t134;

    // 0x180ed3414: sub edi, ecx
    rdi = t137;

    // 0x180ed3416: mov ecx, r11d
    rcx = t133;

    // 0x180ed3419: shr ecx, 0xa
    rcx = t138;

    // 0x180ed341c: and ecx, dword ptr [rbp - 0x138]
    rcx = t139;

    // 0x180ed3427: and eax, edx
    rax = t140;

    // 0x180ed342e: and esi, edi
    rsi = t141;

    // 0x180ed3430: add esi, esi
    rsi = t142;

    // 0x180ed3432: neg esi
    rsi = t143;

    // 0x180ed3434: lea r12d, [rdi + rsi]
    r12 = t144;

    // 0x180ed3438: add r12d, 0x504
    r12 = t145;

    // 0x180ed3445: lea r8d, [rdi + r14]
    r8 = t146;

    // 0x180ed3449: mov r9d, edi
    r9 = t137;

    // 0x180ed344c: and r9d, edx
    r9 = t147;

    // 0x180ed344f: and r8d, edx
    r8 = t148;

    // 0x180ed3452: and r12d, edx
    r12 = t149;

    // 0x180ed345a: mov r13d, r11d
    r13 = t133;

    // 0x180ed345d: shr r13d, 0xb
    r13 = t150;

    // 0x180ed3461: add r15d, r13d
    r15 = t151;

    // 0x180ed346e: seta r10b
    r10 = t152;

    // 0x180ed3472: mov rdx, qword ptr [rbp - 0x318]
    rdx = v4770;

    // 0x180ed3479: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4792;

    // 0x180ed3489: add r15d, r10d
    r15 = t153;

    // 0x180ed348c: mov edx, r15d
    rdx = t153;

    // 0x180ed348f: and edx, edi
    rdx = t154;

    // 0x180ed3494: sub r15d, ecx
    r15 = t155;

    // 0x180ed349c: setb dl
    rdx = t156;

    // 0x180ed34a8: seta sil
    rsi = t157;

    // 0x180ed34af: sub r15d, esi
    r15 = t158;

    // 0x180ed34b2: shr r9d, 0xa
    r9 = t159;

    // 0x180ed34b6: lea r9d, [r9 + r15*2]
    r9 = t160;

    // 0x180ed34bf: and r9d, eax
    r9 = t161;

    // 0x180ed34c6: mov edi, r15d
    rdi = t158;

    // 0x180ed34c9: mov r14d, r15d
    r14 = t158;

    // 0x180ed34d1: and r14d, eax
    r14 = t162;

    // 0x180ed34d4: add edi, edx
    rdi = t163;

    // 0x180ed34dc: seta al
    rax = t164;

    // 0x180ed34df: mov r8d, eax
    r8 = t165;

    // 0x180ed34e5: mov rax, qword ptr [rbp - 0x350]
    rax = v3958;

    // 0x180ed34f6: mov eax, r11d
    rax = t133;

    // 0x180ed34f9: shr eax, 0x16
    rax = t166;

    // 0x180ed34fc: add eax, dword ptr [rbp - 0x158]
    rax = t167;

    // 0x180ed3502: shr r11d, 0x15
    r11 = t168;

    // 0x180ed3506: and r11d, dword ptr [rbp - 0x28]
    r11 = t169;

    // 0x180ed350a: sub eax, r11d
    rax = t170;

    // 0x180ed3512: lea esi, [rdi + rdx]
    rsi = t171;

    // 0x180ed3515: mov edx, esi
    rdx = t171;

    // 0x180ed351c: and edx, ebx
    rdx = t172;

    // 0x180ed351e: sub esi, r8d
    rsi = t173;

    // 0x180ed3521: sub esi, r9d
    rsi = t174;

    // 0x180ed3524: mov r9d, esi
    r9 = t174;

    // 0x180ed3527: and r9d, ebx
    r9 = t175;

    // 0x180ed352a: shl esi, 0xb
    rsi = t176;

    // 0x180ed352d: or r12d, esi
    r12 = t177;

    // 0x180ed3530: mov r15, r12
    r15 = v14429;

    // 0x180ed3536: mov r8d, dword ptr [rbp - 0x48]
    r8 = t154;

    // 0x180ed3542: seta r11b
    r11 = t178;

    // 0x180ed3546: mov rbx, qword ptr [rbp - 0x118]
    rbx = v5889;

    // 0x180ed354d: mov r12, qword ptr [rbp - 0x2f0]
    r12 = v5867;

    // 0x180ed355e: add r13d, r10d
    r13 = t179;

    // 0x180ed356a: sete bl
    rbx = t180;

    // 0x180ed356d: and ebx, r10d
    rbx = t181;

    // 0x180ed3570: or ebx, r11d
    rbx = t182;

    // 0x180ed3573: add ebx, eax
    rbx = t183;

    // 0x180ed357e: sete r10b
    r10 = t184;

    // 0x180ed3582: and r10d, dword ptr [rbp - 0x20]
    r10 = t185;

    // 0x180ed358f: setb al
    rax = t186;

    // 0x180ed3592: or eax, r10d
    rax = t187;

    // 0x180ed359b: seta dil
    rdi = t188;

    // 0x180ed359f: mov r10, qword ptr [rbp - 0x340]
    r10 = v4959;

    // 0x180ed35b1: mov r11d, dword ptr [rbp - 0x18]
    r11 = t189;

    // 0x180ed35b5: add ecx, r11d
    rcx = t190;

    // 0x180ed35b8: neg ecx
    rcx = t191;

    // 0x180ed35c3: sete r10b
    r10 = t192;

    // 0x180ed35c7: and r10d, r11d
    r10 = t193;

    // 0x180ed35ca: or r10d, edi
    r10 = t194;

    // 0x180ed35cd: sub ebx, r10d
    rbx = t195;

    // 0x180ed35d0: shr r14d, 0xa
    r14 = t196;

    // 0x180ed35d4: lea ecx, [r14 + rbx*2]
    rcx = t197;

    // 0x180ed35dd: and ecx, edi
    rcx = t198;

    // 0x180ed35e5: seta dil
    rdi = t199;

    // 0x180ed35eb: mov r10d, dword ptr [rbp - 8]
    r10 = t200;

    // 0x180ed35ef: mov r8d, r10d
    r8 = t200;

    // 0x180ed35f2: add r8w, word ptr [rbp - 0x10]
    r8 = t201;

    // 0x180ed35f7: sete dl
    rdx = t202;

    // 0x180ed35fa: and edx, r10d
    rdx = t203;

    // 0x180ed35fd: or edx, edi
    rdx = t204;

    // 0x180ed35ff: add edx, ecx
    rdx = t205;

    // 0x180ed3601: add ebx, eax
    rbx = t206;

    // 0x180ed3603: sub ebx, edx
    rbx = t207;

    // 0x180ed3605: shl ebx, 0x16
    rbx = t208;

    // 0x180ed360d: and esi, eax
    rsi = t209;

    // 0x180ed360f: or esi, ebx
    rsi = t210;

    // 0x180ed3616: add esi, eax
    rsi = t211;

    // 0x180ed3618: shr esi, 0x14
    rsi = t212;

    // 0x180ed3625: imul rcx, rsi
    rcx = t213;

    // 0x180ed362e: mov rdx, r15
    rdx = v14436;

    // 0x180ed3631: and edx, eax
    rdx = t214;

    // 0x180ed3633: imul r11, rdx, 0x59b60cc3
    r11 = t215;

    // 0x180ed363a: add r11, rcx
    r11 = t216;

    // 0x180ed3642: lea eax, [r11 + rdi]
    rax = t217;

    // 0x180ed3646: mov r15d, eax
    r15 = t217;

    // 0x180ed364e: and r15d, ecx
    r15 = t218;

    // 0x180ed3651: mov esi, r15d
    rsi = t218;

    // 0x180ed3654: shr esi, 7
    rsi = t219;

    // 0x180ed3657: mov ebx, r11d
    rbx = t220;

    // 0x180ed365a: shr ebx, 0xb
    rbx = t221;

    // 0x180ed3668: setb cl
    rcx = t222;

    // 0x180ed366b: add ebx, ecx
    rbx = t223;

    // 0x180ed3672: lea r8d, [rbx + rdi]
    r8 = t224;

    // 0x180ed3676: mov r12d, r8d
    r12 = t224;

    // 0x180ed3679: shl r8d, 4
    r8 = t225;

    // 0x180ed367d: or r8d, esi
    r8 = t226;

    // 0x180ed3680: mov edi, r8d
    rdi = t226;

    // 0x180ed3683: lea esi, [r8 + r11]
    rsi = t227;

    // 0x180ed3687: and r8d, eax
    r8 = t228;

    // 0x180ed368a: add r8d, r8d
    r8 = t229;

    // 0x180ed368d: mov r13d, esi
    r13 = t227;

    // 0x180ed3690: sub r13d, r8d
    r13 = t230;

    // 0x180ed3693: lea r14d, [r9 + r13]
    r14 = t231;

    // 0x180ed369d: mov r8d, r14d
    r8 = t231;

    // 0x180ed36a0: and r8d, 0x1e
    r8 = t232;

    // 0x180ed36a4: mov r9d, r14d
    r9 = t231;

    // 0x180ed36a7: shl r9d, 9
    r9 = t233;

    // 0x180ed36ab: mov eax, r9d
    rax = t233;

    // 0x180ed36ae: and eax, r14d
    rax = t234;

    // 0x180ed36b5: mov edx, r14d
    rdx = t231;

    // 0x180ed36b8: shr r14d, 1
    r14 = t235;

    // 0x180ed36bb: and r14d, 0x1f0
    r14 = t236;

    // 0x180ed36c2: shr r8d, 1
    r8 = t237;

    // 0x180ed36c5: or r8d, r14d
    r8 = t238;

    // 0x180ed36cd: and r12d, eax
    r12 = t239;

    // 0x180ed36d0: and edi, eax
    rdi = t240;

    // 0x180ed36d2: and edx, eax
    rdx = t241;

    // 0x180ed36d7: mov r14d, edx
    r14 = t241;

    // 0x180ed36da: shr r14d, 0xa
    r14 = t242;

    // 0x180ed36e2: add esi, r10d
    rsi = t243;

    // 0x180ed36e5: and esi, eax
    rsi = t244;

    // 0x180ed36f1: seta al
    rax = t245;

    // 0x180ed36f8: lea r14d, [rax + rbx]
    r14 = t246;

    // 0x180ed36fc: mov eax, r14d
    rax = t246;

    // 0x180ed36ff: and eax, edx
    rax = t247;

    // 0x180ed3704: mov rdi, r12
    rdi = v15051;

    // 0x180ed370b: shr r12d, 7
    r12 = t248;

    // 0x180ed370f: shr r11, 0x16
    r11 = t249;

    // 0x180ed371c: setb al
    rax = t250;

    // 0x180ed3727: sete dil
    rdi = t251;

    // 0x180ed372b: and edi, ecx
    rdi = t252;

    // 0x180ed372d: or edi, eax
    rdi = t253;

    // 0x180ed372f: add edi, r11d
    rdi = t254;

    // 0x180ed3737: lea r10d, [rdi + rax]
    r10 = t255;

    // 0x180ed373b: mov ecx, r10d
    rcx = t255;

    // 0x180ed373e: shl ecx, 4
    rcx = t256;

    // 0x180ed3741: or ecx, r12d
    rcx = t257;

    // 0x180ed3744: mov edx, ecx
    rdx = t257;

    // 0x180ed3746: add ecx, r14d
    rcx = t258;

    // 0x180ed3749: shr r15d, 0xa
    r15 = t259;

    // 0x180ed374d: lea eax, [r15 + rbx*2]
    rax = t260;

    // 0x180ed3751: add eax, 0x404
    rax = t261;

    // 0x180ed3756: mov r15, qword ptr [rbp - 0x80]
    r15 = v15051;

    // 0x180ed375a: mov r11d, r15d
    r11 = t239;

    // 0x180ed375d: shr r11d, 6
    r11 = t262;

    // 0x180ed3761: mov r12d, r10d
    r12 = t255;

    // 0x180ed3764: shl r10d, 5
    r10 = t263;

    // 0x180ed3768: or r10d, r11d
    r10 = t264;

    // 0x180ed376b: and r10d, eax
    r10 = t265;

    // 0x180ed3773: and r12d, eax
    r12 = t266;

    // 0x180ed377b: and edx, eax
    rdx = t267;

    // 0x180ed3785: mov ebx, dword ptr [rbp - 0x10]
    rbx = t241;

    // 0x180ed378b: seta al
    rax = t268;

    // 0x180ed378e: mov esi, eax
    rsi = t269;

    // 0x180ed3793: mov rax, qword ptr [rbp - 0x2e8]
    rax = v6856;

    // 0x180ed379a: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6878;

    // 0x180ed37ab: mov rax, qword ptr [rbp - 0x28]
    rax = v15084;

    // 0x180ed37af: mov r14d, eax
    r14 = t242;

    // 0x180ed37b2: shl r14d, 9
    r14 = t270;

    // 0x180ed37b6: mov r11d, r14d
    r11 = t270;

    // 0x180ed37b9: or r11d, r8d
    r11 = t271;

    // 0x180ed37bc: shl r8d, 0xa
    r8 = t272;

    // 0x180ed37c5: and r9d, eax
    r9 = t273;

    // 0x180ed37c8: or r9d, r8d
    r9 = t274;

    // 0x180ed37cb: mov rax, qword ptr [rbp - 0x18]
    rax = v14996;

    // 0x180ed37cf: lea r8d, [r13 + rax*2]
    r8 = t275;

    // 0x180ed37d4: add r8d, r9d
    r8 = t276;

    // 0x180ed37d7: lea edx, [r9 + r13]
    rdx = t277;

    // 0x180ed37db: add edx, 0x279
    rdx = t278;

    // 0x180ed37e1: add r10d, esi
    r10 = t279;

    // 0x180ed37e4: mov esi, ecx
    rsi = t258;

    // 0x180ed37e6: sub esi, r10d
    rsi = t280;

    // 0x180ed37f2: lea r13d, [rsi + rax]
    r13 = t281;

    // 0x180ed37f6: mov r9d, r13d
    r9 = t281;

    // 0x180ed37fe: and r9d, eax
    r9 = t282;

    // 0x180ed3801: and edx, eax
    rdx = t283;

    // 0x180ed380d: seta al
    rax = t284;

    // 0x180ed3810: mov rbx, rax
    rbx = v15565;

    // 0x180ed3818: add eax, r8d
    rax = t285;

    // 0x180ed381e: and eax, esi
    rax = t286;

    // 0x180ed3828: seta sil
    rsi = t287;

    // 0x180ed382f: mov eax, r11d
    rax = t271;

    // 0x180ed3839: shr r11d, 1
    r11 = t288;

    // 0x180ed3841: mov esi, r13d
    rsi = t281;

    // 0x180ed3844: and esi, edx
    rsi = t289;

    // 0x180ed384a: adc si, 0
    rsi = t290;

    // 0x180ed384e: mov rax, r15
    rax = v15311;

    // 0x180ed3851: shr eax, 0xa
    rax = t291;

    // 0x180ed3854: lea r14d, [rax + rdi*2]
    r14 = t292;

    // 0x180ed3858: add r14d, 0x234
    r14 = t293;

    // 0x180ed385f: mov r15d, r12d
    r15 = t266;

    // 0x180ed3862: shr r12d, 6
    r12 = t294;

    // 0x180ed3866: and r12d, r14d
    r12 = t295;

    // 0x180ed3869: shr r15d, 7
    r15 = t296;

    // 0x180ed3877: sete r14b
    r14 = t297;

    // 0x180ed387b: and r14d, dword ptr [rbp - 0x20]
    r14 = t298;

    // 0x180ed3884: add ecx, eax
    rcx = t299;

    // 0x180ed388b: and ecx, eax
    rcx = t300;

    // 0x180ed3896: seta al
    rax = t301;

    // 0x180ed3899: or eax, r14d
    rax = t302;

    // 0x180ed38a6: sete r14b
    r14 = t303;

    // 0x180ed38aa: and r14d, dword ptr [rbp - 0x60]
    r14 = t304;

    // 0x180ed38b5: seta r10b
    r10 = t305;

    // 0x180ed38b9: or r10d, r14d
    r10 = t306;

    // 0x180ed38bc: add r10d, r12d
    r10 = t307;

    // 0x180ed38bf: add r15d, edi
    r15 = t308;

    // 0x180ed38c2: add r15d, eax
    r15 = t309;

    // 0x180ed38c5: sub r15d, r10d
    r15 = t310;

    // 0x180ed38ce: and r12d, r13d
    r12 = t311;

    // 0x180ed38d1: and r13d, 0x600
    r13 = t312;

    // 0x180ed38d8: add r13d, esi
    r13 = t313;

    // 0x180ed38db: mov eax, r13d
    rax = t313;

    // 0x180ed38de: shl eax, 9
    rax = t314;

    // 0x180ed38e1: or eax, r11d
    rax = t315;

    // 0x180ed38e4: mov r11d, r13d
    r11 = t313;

    // 0x180ed38e7: shl r13d, 0xa
    r13 = t316;

    // 0x180ed38eb: add r13d, dword ptr [rbp - 0x118]
    r13 = t317;

    // 0x180ed38f2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v15084;

    // 0x180ed38f6: mov rsi, qword ptr [rbp - 0x38]
    rsi = v15504;

    // 0x180ed38fa: lea ecx, [rcx + rsi*2]
    rcx = t318;

    // 0x180ed38fd: add ecx, 0x404
    rcx = t319;

    // 0x180ed3903: and r13d, ecx
    r13 = t320;

    // 0x180ed3906: mov r10, rbx
    r10 = v15567;

    // 0x180ed3909: add ebx, esi
    rbx = t321;

    // 0x180ed3910: add ebx, ecx
    rbx = t322;

    // 0x180ed3917: and r11d, ecx
    r11 = t323;

    // 0x180ed391a: add r13d, dword ptr [rbp - 0x18]
    r13 = t324;

    // 0x180ed391e: add ebx, eax
    rbx = t325;

    // 0x180ed3920: mov esi, ebx
    rsi = t325;

    // 0x180ed3922: sub esi, r13d
    rsi = t326;

    // 0x180ed3925: neg r13d
    r13 = t327;

    // 0x180ed3928: mov edi, esi
    rdi = t326;

    // 0x180ed3930: and edi, r14d
    rdi = t328;

    // 0x180ed3936: shr edi, 2
    rdi = t329;

    // 0x180ed3939: and ebx, r14d
    rbx = t330;

    // 0x180ed3943: seta r14b
    r14 = t331;

    // 0x180ed3947: add eax, r10d
    rax = t332;

    // 0x180ed394a: mov rcx, r10
    rcx = v15963;

    // 0x180ed3955: sete r10b
    r10 = t333;

    // 0x180ed3959: and r10d, ecx
    r10 = t334;

    // 0x180ed395c: or r10d, r14d
    r10 = t335;

    // 0x180ed395f: mov eax, r11d
    rax = t323;

    // 0x180ed3962: shr eax, 2
    rax = t336;

    // 0x180ed3965: shr r9d, 0xa
    r9 = t337;

    // 0x180ed3969: lea r9d, [r9 + r15*2]
    r9 = t338;

    // 0x180ed396d: add r9d, 0x234
    r9 = t339;

    // 0x180ed3974: and edx, r9d
    rdx = t340;

    // 0x180ed397b: adc dx, 0
    rdx = t341;

    // 0x180ed397f: shr r11d, 1
    r11 = t342;

    // 0x180ed3982: mov r14d, edx
    r14 = t343;

    // 0x180ed3985: shl edx, 9
    rdx = t344;

    // 0x180ed3988: or edx, r11d
    rdx = t345;

    // 0x180ed398b: and edx, r9d
    rdx = t346;

    // 0x180ed398e: shl r14d, 8
    r14 = t347;

    // 0x180ed3995: mov ecx, dword ptr [rbp - 0x28]
    rcx = t328;

    // 0x180ed399b: seta r9b
    r9 = t348;

    // 0x180ed39a6: mov rbx, qword ptr [rbp - 0x348]
    rbx = v6009;

    // 0x180ed39be: sete bl
    rbx = t349;

    // 0x180ed39c1: and ebx, dword ptr [rbp - 0x18]
    rbx = t350;

    // 0x180ed39c4: or ebx, r9d
    rbx = t351;

    // 0x180ed39c7: add ebx, edx
    rbx = t352;

    // 0x180ed39c9: add eax, r15d
    rax = t353;

    // 0x180ed39cc: add eax, r14d
    rax = t354;

    // 0x180ed39cf: add eax, r10d
    rax = t355;

    // 0x180ed39d2: sub eax, ebx
    rax = t356;

    // 0x180ed39d9: add edx, eax
    rdx = t357;

    // 0x180ed39e1: and r9d, edx
    r9 = t358;

    // 0x180ed39e4: shl edx, 9
    rdx = t359;

    // 0x180ed39e7: add r8d, edi
    r8 = t360;

    // 0x180ed39ea: or edi, edx
    rdi = t361;

    // 0x180ed39ec: mov r10, rdx
    r10 = v16356;

    // 0x180ed39ef: and edi, dword ptr [rbp - 8]
    rdi = t362;

    // 0x180ed39f7: add r8d, edx
    r8 = t363;

    // 0x180ed39fa: add r8d, r10d
    r8 = t364;

    // 0x180ed39fd: add edi, edi
    rdi = t365;

    // 0x180ed39ff: mov edx, r8d
    rdx = t364;

    // 0x180ed3a02: sub r8d, edi
    r8 = t366;

    // 0x180ed3a05: mov r10d, dword ptr [rbp - 0x10]
    r10 = t286;

    // 0x180ed3a09: mov edi, r10d
    rdi = t286;

    // 0x180ed3a0c: shr edi, 0xa
    rdi = t367;

    // 0x180ed3a0f: lea ebx, [rdi + rsi*2]
    rbx = t368;

    // 0x180ed3a12: mov edi, r9d
    rdi = t358;

    // 0x180ed3a15: shr r9d, 1
    r9 = t369;

    // 0x180ed3a18: and r9d, ebx
    r9 = t370;

    // 0x180ed3a1b: mov r15d, r9d
    r15 = t370;

    // 0x180ed3a23: and edx, ebx
    rdx = t371;

    // 0x180ed3a25: and r8d, ebx
    r8 = t372;

    // 0x180ed3a2e: shr edi, 2
    rdi = t373;

    // 0x180ed3a38: seta r9b
    r9 = t374;

    // 0x180ed3a42: mov rdx, qword ptr [rbp - 0x330]
    rdx = v6896;

    // 0x180ed3a4d: seta bl
    rbx = t375;

    // 0x180ed3a50: mov r10, qword ptr [rbp - 0x338]
    r10 = v7043;

    // 0x180ed3a57: mov r11d, dword ptr [rbp - 0x228]
    r11 = t64;

    // 0x180ed3a62: mov r10d, edi
    r10 = t373;

    // 0x180ed3a65: add r10d, esi
    r10 = t376;

    // 0x180ed3a68: add r10d, r9d
    r10 = t377;

    // 0x180ed3a6b: mov edx, r10d
    rdx = t377;

    // 0x180ed3a6e: sub edx, r15d
    rdx = t378;

    // 0x180ed3a71: sub edx, ebx
    rdx = t379;

    // 0x180ed3a73: mov esi, edx
    rsi = t379;

    // 0x180ed3a75: and esi, r12d
    rsi = t380;

    // 0x180ed3a78: shl edx, 0xb
    rdx = t381;

    // 0x180ed3a7b: or r8d, edx
    r8 = t382;

    // 0x180ed3a7e: and r10d, r12d
    r10 = t383;

    // 0x180ed3a88: seta r11b
    r11 = t384;

    // 0x180ed3a8e: mov r14d, r9d
    r14 = t385;

    // 0x180ed3a91: add r14w, di
    r14 = t386;

    // 0x180ed3a95: sete cl
    rcx = t387;

    // 0x180ed3a98: and ecx, r9d
    rcx = t388;

    // 0x180ed3a9b: or ecx, r11d
    rcx = t389;

    // 0x180ed3aa0: mov r9d, ebx
    r9 = t390;

    // 0x180ed3aa3: add r9w, r15w
    r9 = t391;

    // 0x180ed3aa7: sete dil
    rdi = t392;

    // 0x180ed3aab: and edi, ebx
    rdi = t393;

    // 0x180ed3ab3: mov rsi, qword ptr [rbp - 0x2e0]
    rsi = v8447;

    // 0x180ed3aba: mov r9, qword ptr [rbp - 0x2c8]
    r9 = v8486;

    // 0x180ed3ac5: seta bl
    rbx = t394;

    // 0x180ed3ac8: mov r9, qword ptr [rbp - 0x2d8]
    r9 = v8651;

    // 0x180ed3acf: mov r10, qword ptr [rbp - 0x2d0]
    r10 = v8678;

    // 0x180ed3ada: or ebx, edi
    rbx = t395;

    // 0x180ed3adc: add eax, ecx
    rax = t396;

    // 0x180ed3ade: add eax, 0x11a
    rax = t397;

    // 0x180ed3ae3: sub eax, ebx
    rax = t398;

    // 0x180ed3aea: and edx, ecx
    rdx = t399;

    // 0x180ed3aec: shl eax, 0x16
    rax = t400;

    // 0x180ed3aef: or edx, eax
    rdx = t401;

    // 0x180ed3af6: and r8d, eax
    r8 = t402;

    // 0x180ed3af9: shr edx, 0x14
    rdx = t403;

    // 0x180ed3b06: imul rax, rdx
    rax = t404;

    // 0x180ed3b0a: imul rcx, r8, -0x10c1ab03
    rcx = t405;

    // 0x180ed3b11: add rcx, rax
    rcx = t406;

    // 0x180ed3b19: lea r10d, [rcx + rax]
    r10 = t407;

    // 0x180ed3b1d: mov eax, r10d
    rax = t407;

    // 0x180ed3b20: and al, 2
    rax = t408;

    // 0x180ed3b22: add al, al
    rax = t409;

    // 0x180ed3b24: lea esi, [r10 + 2]
    rsi = t410;

    // 0x180ed3b28: mov ebx, esi
    rbx = t410;

    // 0x180ed3b2a: sub sil, al
    rsi = t411;

    // 0x180ed3b2d: mov edx, r10d
    rdx = t407;

    // 0x180ed3b30: and edx, r12d
    rdx = t412;

    // 0x180ed3b33: mov edi, r10d
    rdi = t407;

    // 0x180ed3b36: and dil, 0x1f
    rdi = t413;

    // 0x180ed3b3a: and bl, 0x1f
    rbx = t414;

    // 0x180ed3b3d: mov eax, r10d
    rax = t407;

    // 0x180ed3b40: shr al, 5
    rax = t415;

    // 0x180ed3b46: adc al, 0
    rax = t416;

    // 0x180ed3b48: and sil, 0x1f
    rsi = t417;

    // 0x180ed3b4f: sbb al, 0
    rax = t418;

    // 0x180ed3b51: shl al, 5
    rax = t419;

    // 0x180ed3b54: or al, sil
    rax = t420;

    // 0x180ed3b61: mov r14, qword ptr [rbp - 0x140]
    r14 = v2807;

    // 0x180ed3b6b: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3239;

    // 0x180ed3b82: mov r15, qword ptr [rbp - 0x260]
    r15 = v3276;

    // 0x180ed3b99: mov r11, qword ptr [rbp - 0x168]
    r11 = v2820;

    // 0x180ed3ba4: add rdi, r8
    rdi = v16998;

    // 0x180ed3ba7: mov r13, qword ptr [rbp - 0x160]
    r13 = v2928;

    // 0x180ed3bae: imul rdi, r13
    rdi = v17012;

    // 0x180ed3be9: lea r8d, [rcx + 0x57a]
    r8 = t421;

    // 0x180ed3bf0: mov r9d, r8d
    r9 = t421;

    // 0x180ed3bf3: and r9d, r12d
    r9 = t422;

    // 0x180ed3bf6: and r10d, 2
    r10 = t423;

    // 0x180ed3bfa: add r10d, r10d
    r10 = t424;

    // 0x180ed3c01: sub r8d, r10d
    r8 = t425;

    // 0x180ed3c04: and r8d, r12d
    r8 = t426;

    // 0x180ed3c07: mov edi, ecx
    rdi = t427;

    // 0x180ed3c09: shr edi, 0xb
    rdi = t428;

    // 0x180ed3c1a: setb sil
    rsi = t429;

    // 0x180ed3c1e: add edi, esi
    rdi = t430;

    // 0x180ed3c24: mov ebx, edi
    rbx = t430;

    // 0x180ed3c26: adc bx, 0x51f
    rbx = t431;

    // 0x180ed3c2b: mov edx, ebx
    rdx = t432;

    // 0x180ed3c2d: and edx, r12d
    rdx = t433;

    // 0x180ed3c34: sbb bx, 0
    rbx = t434;

    // 0x180ed3c38: mov r9d, ebx
    r9 = t435;

    // 0x180ed3c3b: shl ebx, 0xb
    rbx = t436;

    // 0x180ed3c3e: or ebx, r8d
    rbx = t437;

    // 0x180ed3c41: and r9d, r12d
    r9 = t438;

    // 0x180ed3c44: shr rcx, 0x16
    rcx = t439;

    // 0x180ed3c4e: lea r10d, [rdi + r8]
    r10 = t440;

    // 0x180ed3c59: and r12d, r10d
    r12 = t441;

    // 0x180ed3c62: setb r10b
    r10 = t442;

    // 0x180ed3c71: sete dil
    rdi = t443;

    // 0x180ed3c75: and edi, esi
    rdi = t444;

    // 0x180ed3c77: or edi, r10d
    rdi = t445;

    // 0x180ed3c7a: add edi, ecx
    rdi = t446;

    // 0x180ed3c87: mov ecx, edi
    rcx = t446;

    // 0x180ed3c89: adc cx, 0x214
    rcx = t447;

    // 0x180ed3c99: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v9638;

    // 0x180ed3ca3: sbb cx, 0
    rcx = t448;

    // 0x180ed3ca7: shl ecx, 0x16
    rcx = t449;

    // 0x180ed3caf: and ebx, eax
    rbx = t450;

    // 0x180ed3cb1: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v3347;

    // 0x180ed3cb8: sub ebx, r10d
    rbx = t451;

    // 0x180ed3cbb: add ebx, ecx
    rbx = t452;

    // 0x180ed3cca: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3239;

    // 0x180ed3cf5: add rdx, rcx
    rdx = v17487;

    // 0x180ed3d08: imul rdx, r13
    rdx = v17499;

    // 0x180ed3d23: mov rsi, qword ptr [rbp - 0x320]
    rsi = v7983;

    // 0x180ed3d2a: xor rsi, rdx
    rsi = v17555;

    // 0x180ed3d31: mov rcx, rsi
    rcx = v17566;

    // 0x180ed3d38: mov rdi, rsi
    rdi = v17566;

    // 0x180ed3d4f: mov r11, rcx
    r11 = v17597;

    // 0x180ed3d6a: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2794;

    // 0x180ed3d71: mov r8, r9
    r8 = v17627;

    // 0x180ed3d74: xor r8, rax
    r8 = v17625;

    // 0x180ed3d7b: mov rcx, r8
    rcx = v17638;

    // 0x180ed3d82: mov rsi, r8
    rsi = v17638;

    // 0x180ed3daa: mov r8, r9
    r8 = v17627;

    // 0x180ed3dad: mov r12, r9
    r12 = v17627;

    // 0x180ed3db0: xor r8, rdi
    r8 = v17688;

    // 0x180ed3db7: mov rcx, r8
    rcx = v17701;

    // 0x180ed3dbe: mov rax, r8
    rax = v17701;

    // 0x180ed3ddc: mov r8, r9
    r8 = v17627;

    // 0x180ed3ddf: xor r8, rdi
    r8 = v17748;

    // 0x180ed3de6: mov rcx, r8
    rcx = v17759;

    // 0x180ed3ded: mov r9, r8
    r9 = v17759;

    // 0x180ed3e1b: mov r8, qword ptr [rbp - 0x70]
    r8 = v2898;

    // 0x180ed3e23: add ebx, r10d
    rbx = t453;

    // 0x180ed3e31: mov rdi, r14
    rdi = v16957;

    // 0x180ed3e48: mov r11, r14
    r11 = v16957;

    // 0x180ed3e67: imul rdx, qword ptr [rbp - 0x198]
    rdx = v17669;

    // 0x180ed3e82: mov r8, r12
    r8 = v17692;

    // 0x180ed3e85: xor r8, rsi
    r8 = v17938;

    // 0x180ed3e8c: mov rcx, r8
    rcx = v17949;

    // 0x180ed3e93: mov r9, r8
    r9 = v17949;

    // 0x180ed3eba: mov r9, rsi
    r9 = v18013;

    // 0x180ed3ec7: mov r8, r12
    r8 = v17692;

    // 0x180ed3eca: xor r8, rsi
    r8 = v18017;

    // 0x180ed3ed1: mov rcx, r8
    rcx = v18028;

    // 0x180ed3ed8: mov r10, r8
    r10 = v18028;

    // 0x180ed3f11: mov rax, qword ptr [rbp - 0x268]
    rax = v3887;

    // 0x180ed3f18: mov r10, rax
    r10 = v18117;

    // 0x180ed3f1b: xor r10, r8
    r10 = v18115;

    // 0x180ed3f22: mov rcx, r10
    rcx = v18128;

    // 0x180ed3f29: mov rdi, r10
    rdi = v18128;

    // 0x180ed3f33: add r14, rdx
    r14 = v17918;

    // 0x180ed3f36: mov rdx, rax
    rdx = v18117;

    // 0x180ed3f39: mov r9, rax
    r9 = v18117;

    // 0x180ed3f3c: xor rdx, rsi
    rdx = v18017;

    // 0x180ed3f43: mov rcx, rdx
    rcx = v18176;

    // 0x180ed3f4a: mov rax, rdx
    rax = v18176;

    // 0x180ed3f65: mov r10, r13
    r10 = v17020;

    // 0x180ed3f7c: imul r12, rcx
    r12 = v18251;

    // 0x180ed3fd5: mov rsi, r9
    rsi = v18167;

    // 0x180ed3fd8: xor rsi, rdx
    rsi = v18345;

    // 0x180ed3fdf: mov rcx, rsi
    rcx = v18356;

    // 0x180ed3fe6: mov rdi, rsi
    rdi = v18356;

    // 0x180ed4023: mov rsi, r9
    rsi = v18167;

    // 0x180ed4026: xor rsi, rdx
    rsi = v18443;

    // 0x180ed402d: mov rcx, rsi
    rcx = v18454;

    // 0x180ed4034: mov rdi, rsi
    rdi = v18454;

    // 0x180ed4077: mov rdi, r9
    rdi = v18167;

    // 0x180ed407a: xor rdi, rsi
    rdi = v18555;

    // 0x180ed4081: mov rcx, rdi
    rcx = v18566;

    // 0x180ed4088: mov r8, rdi
    r8 = v18566;

    // 0x180ed40a3: mov rax, r8
    rax = v18606;

    // 0x180ed40ac: sub rax, r13
    rax = v18634;

    // 0x180ed40c6: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2794;

    // 0x180ed40cd: mov r12, rsi
    r12 = v18662;

    // 0x180ed40d0: xor r12, rax
    r12 = v18660;

    // 0x180ed40d7: mov rcx, r12
    rcx = v18673;

    // 0x180ed40de: mov r15, r12
    r15 = v18673;

    // 0x180ed40fe: add rcx, r11
    rcx = v18272;

    // 0x180ed411f: mov r12, rsi
    r12 = v18662;

    // 0x180ed4122: mov rdi, rsi
    rdi = v18662;

    // 0x180ed4125: xor r12, rax
    r12 = v18768;

    // 0x180ed412c: mov rcx, r12
    rcx = v18781;

    // 0x180ed4133: mov rdx, r12
    rdx = v18781;

    // 0x180ed4151: mov rax, rdi
    rax = v18772;

    // 0x180ed4154: mov r10, rdi
    r10 = v18772;

    // 0x180ed4157: xor rax, rsi
    rax = v18828;

    // 0x180ed415e: mov rcx, rax
    rcx = v18841;

    // 0x180ed4165: mov r12, rax
    r12 = v18841;

    // 0x180ed4193: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2807;

    // 0x180ed419a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2898;

    // 0x180ed41bd: mov r15, r10
    r15 = v18832;

    // 0x180ed41c0: xor r15, rsi
    r15 = v18943;

    // 0x180ed41c7: mov rcx, r15
    rcx = v18954;

    // 0x180ed41ce: mov r12, r15
    r12 = v18954;

    // 0x180ed41f8: mov rdi, rsi
    rdi = v19025;

    // 0x180ed4205: mov r15, r10
    r15 = v18832;

    // 0x180ed4208: xor r15, rsi
    r15 = v19029;

    // 0x180ed420f: mov rcx, r15
    rcx = v19040;

    // 0x180ed4216: mov r12, r15
    r12 = v19040;

    // 0x180ed4220: mov rcx, qword ptr [rbp - 0x20]
    rcx = v17063;

    // 0x180ed4224: mov r10, qword ptr [rbp - 0x60]
    r10 = v17082;

    // 0x180ed422c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v17858;

    // 0x180ed4233: mov r10, qword ptr [rbp - 0x108]
    r10 = v17903;

    // 0x180ed4257: mov rcx, r12
    rcx = v19118;

    // 0x180ed4261: sub rcx, r13
    rcx = v19146;

    // 0x180ed4264: sub rcx, r9
    rcx = v19154;

    // 0x180ed4267: sub rcx, r8
    rcx = v19162;

    // 0x180ed4287: add r11, qword ptr [rbp - 0x68]
    r11 = v19208;

    // 0x180ed428b: add r11, r8
    r11 = v19216;

    // 0x180ed429f: add rax, rdx
    rax = v19234;

    // 0x180ed42b3: mov r14, qword ptr [rbp - 0x140]
    r14 = v2807;

    // 0x180ed42bd: sub rcx, qword ptr [rbp - 0x270]
    rcx = t454;

    // 0x180ed42ce: add rax, rcx
    rax = t455;

    // 0x180ed42ef: mov rsi, qword ptr [rbp - 0x370]
    rsi = v3742;

    // 0x180ed42f6: imul rdi, rsi
    rdi = t456;

    // 0x180ed42fa: sub rsi, rdx
    rsi = t457;

    // 0x180ed4307: add rsi, rbx
    rsi = t458;

    // 0x180ed430a: mov rcx, qword ptr [rbp - 0x280]
    rcx = v3807;

    // 0x180ed4311: sub rcx, qword ptr [rbp - 0x278]
    rcx = t459;

    // 0x180ed4318: mov r9, qword ptr [rbp - 0x198]
    r9 = v8372;

    // 0x180ed431f: imul rcx, r9
    rcx = v19339;

    // 0x180ed4323: imul rax, r9
    rax = v19286;

    // 0x180ed4327: mov r8, qword ptr [rbp - 0x18]
    r8 = v18057;

    // 0x180ed432b: or r9, r8
    r9 = v19347;

    // 0x180ed432e: imul r9, rsi
    r9 = v19329;

    // 0x180ed433f: mov r10, r11
    r10 = v19372;

    // 0x180ed4342: mov r14, r11
    r14 = v19372;

    // 0x180ed434f: sub r10, r9
    r10 = t460;

    // 0x180ed435c: add r11, r10
    r11 = t461;

    // 0x180ed435f: mov r10, r11
    r10 = v19412;

    // 0x180ed4362: mov r12, qword ptr [rbp - 0x28]
    r12 = v18231;

    // 0x180ed4366: imul r10, r12
    r10 = v19420;

    // 0x180ed436a: sub rdi, rdx
    rdi = t462;

    // 0x180ed436d: sub rdi, r9
    rdi = t463;

    // 0x180ed4370: add r9, r10
    r9 = t464;

    // 0x180ed4373: sub r11, r10
    r11 = t465;

    // 0x180ed4376: sub rdi, r10
    rdi = t466;

    // 0x180ed4379: sub rsi, r9
    rsi = t467;

    // 0x180ed437c: mov r10, rsi
    r10 = v19468;

    // 0x180ed437f: mov r13, qword ptr [rbp - 0x48]
    r13 = v18295;

    // 0x180ed4387: sub r11, r10
    r11 = v19452;

    // 0x180ed438a: mov r15, qword ptr [rbp - 0x10]
    r15 = v18704;

    // 0x180ed4392: sub rdi, r10
    rdi = v19460;

    // 0x180ed4395: sub rdi, r11
    rdi = v19498;

    // 0x180ed4398: add rdi, rbx
    rdi = t468;

    // 0x180ed439b: add rdx, r9
    rdx = t469;

    // 0x180ed439e: sub rsi, r10
    rsi = v19468;

    // 0x180ed43a1: add rdx, r10
    rdx = v19522;

    // 0x180ed43a4: sub rsi, r11
    rsi = v19530;

    // 0x180ed43a7: add rdx, r11
    rdx = v19538;

    // 0x180ed43aa: mov r10, qword ptr [rbp - 8]
    r10 = v18917;

    // 0x180ed43b2: sub rsi, rdi
    rsi = v19546;

    // 0x180ed43b5: add rdx, rdi
    rdx = v19554;

    // 0x180ed43c2: add rdi, rdx
    rdi = t470;

    // 0x180ed43c5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v19190;

    // 0x180ed43cd: add rdi, rsi
    rdi = v19586;

    // 0x180ed43d4: add rcx, qword ptr [rbp - 0x278]
    rcx = t471;

    // 0x180ed43db: mov rdi, qword ptr [rbp - 0x378]
    rdi = v3755;

    // 0x180ed43e2: sub rdi, rcx
    rdi = t472;

    // 0x180ed43e5: mov r9, r8
    r9 = v19357;

    // 0x180ed43ec: mov rdx, r14
    rdx = v19381;

    // 0x180ed43ef: sub rdx, rcx
    rdx = t473;

    // 0x180ed43f2: sub rdx, r9
    rdx = v19645;

    // 0x180ed43f5: sub rdi, r9
    rdi = v19629;

    // 0x180ed43f8: add r9, rcx
    r9 = v19619;

    // 0x180ed4405: add rdx, rcx
    rdx = t474;

    // 0x180ed4408: mov rsi, rdx
    rsi = v19679;

    // 0x180ed440b: imul rsi, r12
    rsi = v19687;

    // 0x180ed440f: sub rdi, rsi
    rdi = t475;

    // 0x180ed4412: sub rdx, rsi
    rdx = t476;

    // 0x180ed4415: add r9, rsi
    r9 = t477;

    // 0x180ed4418: mov rsi, rdi
    rsi = v19693;

    // 0x180ed441f: sub rdx, rsi
    rdx = v19701;

    // 0x180ed4422: sub rdi, rsi
    rdi = v19693;

    // 0x180ed4425: add r9, rsi
    r9 = v19709;

    // 0x180ed4428: mov r14, r15
    r14 = v19492;

    // 0x180ed442f: sub rdi, rdx
    rdi = v19731;

    // 0x180ed4432: add r9, rdx
    r9 = v19739;

    // 0x180ed4435: mov rdx, rbx
    rdx = v19594;

    // 0x180ed4438: mov r15, rbx
    r15 = v19594;

    // 0x180ed443b: or rdx, r10
    rdx = v19562;

    // 0x180ed443e: mov rbx, r10
    rbx = v19562;

    // 0x180ed4445: add r9, rdi
    r9 = v19761;

    // 0x180ed444c: add rax, qword ptr [rbp - 0x270]
    rax = t478;

    // 0x180ed4453: mov r10, qword ptr [rbp - 0x380]
    r10 = v3768;

    // 0x180ed445a: sub r10, rax
    r10 = t479;

    // 0x180ed445d: mov rsi, r8
    rsi = v19357;

    // 0x180ed446e: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2807;

    // 0x180ed4478: add rax, rsi
    rax = v19805;

    // 0x180ed447b: sub rdi, rax
    rdi = t480;

    // 0x180ed4488: add r9, rdi
    r9 = t481;

    // 0x180ed448b: mov r8, r9
    r8 = v19858;

    // 0x180ed448e: imul r8, r12
    r8 = v19866;

    // 0x180ed4492: add rsi, r8
    rsi = v19868;

    // 0x180ed4495: mov rdi, r10
    rdi = v19815;

    // 0x180ed4498: sub rdi, rsi
    rdi = t482;

    // 0x180ed449f: sub r9, rdi
    r9 = v19858;

    // 0x180ed44a2: sub r9, r8
    r9 = t483;

    // 0x180ed44a5: add r8, rax
    r8 = t484;

    // 0x180ed44a8: add r8, rdi
    r8 = v19910;

    // 0x180ed44af: add r8, r9
    r8 = v19918;

    // 0x180ed44b2: mov rsi, qword ptr [rbp - 0x118]
    rsi = v17283;

    // 0x180ed44b9: shl esi, 0xb
    rsi = t485;

    // 0x180ed44bc: add esi, dword ptr [rbp - 0x38]
    rsi = t486;

    // 0x180ed44c4: and esi, eax
    rsi = t487;

    // 0x180ed44c6: mov rax, qword ptr [rbp - 0x110]
    rax = v17349;

    // 0x180ed44cd: shl eax, 0x16
    rax = t488;

    // 0x180ed44d0: add esi, eax
    rsi = t489;

    // 0x180ed44d2: add esi, 0x85000000
    rsi = t490;

    // 0x180ed44d8: add rsi, 2
    rsi = t491;

    // 0x180ed44dc: mov rax, rsi
    rax = v19995;

    // 0x180ed44df: sub rax, qword ptr [rbp - 0x40]
    rax = t492;

    // 0x180ed44e9: setb dil
    rdi = t493;

    // 0x180ed44f0: sbb edi, 0
    rdi = t494;

    // 0x180ed44f3: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v17528;

    // 0x180ed44fa: mov r9, qword ptr [rbp - 0x158]
    r9 = v17839;

    // 0x180ed4516: and rax, rsi
    rax = t495;

    // 0x180ed4519: shl rdi, 0x29
    rdi = t496;

    // 0x180ed451d: or rax, rdi
    rax = t497;

    // 0x180ed452a: imul r12, rax
    r12 = t498;

    // 0x180ed452e: sub r12, r8
    r12 = t499;

    // 0x180ed4531: mov r9, rbx
    r9 = v19780;

    // 0x180ed4538: sub rax, r8
    rax = t500;

    // 0x180ed453b: sub rax, r12
    rax = v20103;

    // 0x180ed453e: add r12, r8
    r12 = v19930;

    // 0x180ed4545: add r12, rax
    r12 = v20119;

    // 0x180ed4552: mov rdi, qword ptr [rbp - 0x288]
    rdi = v3224;

    // 0x180ed455d: mov r8, qword ptr [rbp - 0x388]
    r8 = v3781;

    // 0x180ed4564: sub rax, r8
    rax = v20143;

    // 0x180ed4581: sub rdi, r8
    rdi = v20141;

    // 0x180ed458f: sub rdi, rsi
    rdi = v20184;

    // 0x180ed45a3: add rsi, rax
    rsi = v20196;

    // 0x180ed45aa: mov rsi, qword ptr [rbp - 0x390]
    rsi = v3794;

    // 0x180ed45b1: mov r11, qword ptr [rbp - 0xa8]
    r11 = v19372;

    // 0x180ed45b8: sub rsi, r11
    rsi = t501;

    // 0x180ed45c5: add rax, rsi
    rax = t502;

    // 0x180ed45c8: mov r8, qword ptr [rbp - 0x98]
    r8 = v18412;

    // 0x180ed45d8: mov r10, rcx
    r10 = v19831;

    // 0x180ed45f1: mov r8, r11
    r8 = v20241;

    // 0x180ed460a: or rcx, rdx
    rcx = v19773;

    // 0x180ed4611: mov r11, rcx
    r11 = v20331;

    // 0x180ed4618: add r8, rax
    r8 = v20338;

    // 0x180ed4622: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3729;

    // 0x180ed4629: mov rsi, qword ptr [rbp - 0x280]
    rsi = v3807;

    // 0x180ed4630: sub rax, rsi
    rax = t503;

    // 0x180ed4637: mov rbx, rax
    rbx = v20386;

    // 0x180ed4644: mov rcx, r10
    rcx = v20272;

    // 0x180ed464a: mov r8, qword ptr [rbp - 0x70]
    r8 = v2898;

    // 0x180ed4657: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3347;

    // 0x180ed465e: mov r10, rdx
    r10 = v20427;

    // 0x180ed4661: shr r10, cl
    r10 = t504;

    // 0x180ed4664: add rbx, rsi
    rbx = v20376;

    // 0x180ed4678: imul rcx, r10
    rcx = t505;

    // 0x180ed467c: sub rcx, rdx
    rcx = t506;

    // 0x180ed4683: sub r10, rdx
    r10 = t507;

    // 0x180ed4686: add rdx, rcx
    rdx = v20427;

    // 0x180ed4689: sub r10, rcx
    r10 = v20475;

    // 0x180ed4690: add r10, rdx
    r10 = v20483;

    // 0x180ed4693: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2794;

    // 0x180ed46bb: add rdx, rcx
    rdx = v20533;

    // 0x180ed46c2: mov rax, qword ptr [rbp - 0x168]
    rax = v2820;

    // 0x180ed46d4: mov rcx, r8
    rcx = v20405;

    // 0x180ed46d7: or rcx, rax
    rcx = v20577;

    // 0x180ed46ec: mov rdx, qword ptr [rbp - 0x80]
    rdx = v18430;

    // 0x180ed46f2: mov rax, rcx
    rax = v20586;

    // 0x180ed46f5: or rax, r15
    rax = v20620;

    // 0x180ed46f8: or rax, rdx
    rax = v20622;

    // 0x180ed4705: imul rcx, rax
    rcx = v20636;

    // 0x180ed4713: mul rdx
    rax = v20642;

    // 0x180ed4716: add rdx, rcx
    rdx = v20638;

    // 0x180ed4733: mov rdx, qword ptr [rbp - 0x398]
    rdx = v3859;

    // 0x180ed473e: mov rsi, qword ptr [rbp - 0x3a0]
    rsi = v3846;

    // 0x180ed4753: mov r15, rdx
    r15 = v20690;

    // 0x180ed4756: add r15, rsi
    r15 = v20685;

    // 0x180ed4759: add r15, rcx
    r15 = v20679;

    // 0x180ed4766: mov rcx, qword ptr [rbp - 0x268]
    rcx = v3887;

    // 0x180ed4774: mov rdx, rcx
    rdx = v20734;

    // 0x180ed4793: add rdx, rcx
    rdx = v20745;

    // 0x180ed47cc: mov r9, rdx
    r9 = v20755;

    // 0x180ed486c: mov rsi, qword ptr [rbp - 0x3a8]
    rsi = v2673;

    // 0x180ed4873: mov r11, qword ptr [rbp - 0x108]
    r11 = v19246;

    // 0x180ed487d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v19600;

    // 0x180ed4885: mov rcx, qword ptr [rbp - 0x68]
    rcx = v19786;

    // 0x180ed4894: mov rcx, qword ptr [rbp - 0x40]
    rcx = v20220;

    // 0x180ed489f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v20355;

    // 0x180ed48ad: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v20438;

    // 0x180ed48c2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v20545;

    // 0x180ed48d7: mov r8, qword ptr [rbp - 0xb0]
    r8 = v20689;

    // 0x180ed48e5: mov r12, rsi
    r12 = v21100;

    // 0x180ed490a: mov rax, qword ptr [rbp - 0x3b0]
    rax = v3872;

    // 0x180ed4919: add rax, rdx
    rax = v21299;

    // 0x180ed4934: mov r8, qword ptr [rbp - 0x10]
    r8 = v18704;

    // 0x180ed4946: sub rcx, rax
    rcx = v21355;

    // 0x180ed4949: mov r9, qword ptr [rbp - 8]
    r9 = v18917;

    // 0x180ed4951: mov rdx, qword ptr [rbp - 0x60]
    rdx = v19118;

    // 0x180ed4955: sub rdx, rax
    rdx = v21371;

    // 0x180ed4958: sub rdx, rcx
    rdx = v21373;

    // 0x180ed495b: mov rsi, rdx
    rsi = v21381;

    // 0x180ed496b: add rax, qword ptr [rbp - 0x290]
    rax = v3716;

    // 0x180ed4972: add rax, rcx
    rax = v21401;

    // 0x180ed4982: mov r10, qword ptr [rbp - 0x20]
    r10 = v19190;

    // 0x180ed498a: add rcx, rdx
    rcx = v21419;

    // 0x180ed4995: mov rax, qword ptr [rbp - 0x360]
    rax = v8251;

    // 0x180ed499c: or rax, qword ptr [rbp - 0x358]
    rax = v8355;

    // 0x180ed49a3: or rax, qword ptr [rbp - 0x18]
    rax = v18057;

    // 0x180ed49a7: mov rcx, qword ptr [rbp - 0x368]
    rcx = v8142;

    // 0x180ed49ae: or rcx, rax
    rcx = v21461;

    // 0x180ed49d7: add rcx, rdx
    rcx = v21489;

    // 0x180ed49da: imul rcx, qword ptr [rbp - 0x28]
    rcx = v21491;

    // 0x180ed49f4: sub rdx, rsi
    rdx = v21503;

    // 0x180ed4a08: sub rdx, rdi
    rdx = v21525;

    // 0x180ed4a1c: sub rdx, r8
    rdx = v21547;

    // 0x180ed4a30: add rax, qword ptr [rbp - 0x298]
    rax = v2792;

    // 0x180ed4a3a: add rax, rsi
    rax = v21599;

    // 0x180ed4a3d: add rax, rdi
    rax = v21607;

    // 0x180ed4a40: add rax, r8
    rax = v21615;

    // 0x180ed4a43: add rax, r9
    rax = v21623;

    // 0x180ed4a5d: pop rbp
    rbp = v2057;

    // 0x1803975da: mov rsp, r12
    rsp = v21241;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v21115;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v21128;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v20131;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v21152;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v21165;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v21178;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v20503;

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
    rax = v21202;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v21320;

    // 0x1803975ea: call r10
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t508;
    *(uint8_t*)0x7fff001fee4e = t509;
    *(uint8_t*)0x7fff001fee4d = t510;
    *(uint8_t*)0x7fff001fee4c = t511;
    *(uint8_t*)0x7fff001fee4b = t512;
    *(uint8_t*)0x7fff001fee4a = t513;
    *(uint8_t*)0x7fff001fee49 = t514;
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
    *(uint8_t*)0x7fff001fee7f = t515;
    *(uint8_t*)0x7fff001fee7e = t516;
    *(uint8_t*)0x7fff001fee7d = t517;
    *(uint8_t*)0x7fff001fee7c = t518;
    *(uint8_t*)0x7fff001fee7b = t519;
    *(uint8_t*)0x7fff001fee7a = t520;
    *(uint8_t*)0x7fff001fee79 = t521;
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
    *(uint8_t*)0x7fff001fee27 = t522;
    *(uint8_t*)0x7fff001fee26 = t523;
    *(uint8_t*)0x7fff001fee25 = t524;
    *(uint8_t*)0x7fff001fee24 = t525;
    *(uint8_t*)0x7fff001fee23 = t526;
    *(uint8_t*)0x7fff001fee22 = t527;
    *(uint8_t*)0x7fff001fee21 = t528;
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
    *(uint8_t*)0x7fff001feebf = t529;
    *(uint8_t*)0x7fff001feebe = t530;
    *(uint8_t*)0x7fff001feebd = t531;
    *(uint8_t*)0x7fff001feebc = t532;
    *(uint8_t*)0x7fff001feebb = t533;
    *(uint8_t*)0x7fff001feeba = t534;
    *(uint8_t*)0x7fff001feeb9 = t535;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t536;
    *(uint8_t*)0x7fff001feec6 = t537;
    *(uint8_t*)0x7fff001feec5 = t538;
    *(uint8_t*)0x7fff001feec4 = t539;
    *(uint8_t*)0x7fff001feec3 = t540;
    *(uint8_t*)0x7fff001feec2 = t541;
    *(uint8_t*)0x7fff001feec1 = t542;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t543;
    *(uint8_t*)0x7fff001feee6 = t544;
    *(uint8_t*)0x7fff001feee5 = t545;
    *(uint8_t*)0x7fff001feee4 = t546;
    *(uint8_t*)0x7fff001feee3 = t547;
    *(uint8_t*)0x7fff001feee2 = t548;
    *(uint8_t*)0x7fff001feee1 = t549;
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
    *(uint8_t*)0x7fff001feeff = t550;
    *(uint8_t*)0x7fff001feefe = t551;
    *(uint8_t*)0x7fff001feefd = t552;
    *(uint8_t*)0x7fff001feefc = t553;
    *(uint8_t*)0x7fff001feefb = t554;
    *(uint8_t*)0x7fff001feefa = t555;
    *(uint8_t*)0x7fff001feef9 = t556;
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
    *(uint8_t*)0x7fff001fef0f = t557;
    *(uint8_t*)0x7fff001fef0e = t558;
    *(uint8_t*)0x7fff001fef0d = t559;
    *(uint8_t*)0x7fff001fef0c = t560;
    *(uint8_t*)0x7fff001fef0b = t561;
    *(uint8_t*)0x7fff001fef0a = t562;
    *(uint8_t*)0x7fff001fef09 = t563;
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
    *(uint8_t*)0x7fff001fef37 = t564;
    *(uint8_t*)0x7fff001fef36 = t565;
    *(uint8_t*)0x7fff001fef35 = t566;
    *(uint8_t*)0x7fff001fef34 = t567;
    *(uint8_t*)0x7fff001fef33 = t568;
    *(uint8_t*)0x7fff001fef32 = t569;
    *(uint8_t*)0x7fff001fef31 = t570;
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
    *(uint8_t*)0x7fff001fef67 = t571;
    *(uint8_t*)0x7fff001fef66 = t572;
    *(uint8_t*)0x7fff001fef65 = t573;
    *(uint8_t*)0x7fff001fef64 = t574;
    *(uint8_t*)0x7fff001fef63 = t575;
    *(uint8_t*)0x7fff001fef62 = t576;
    *(uint8_t*)0x7fff001fef61 = t577;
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
    *(uint8_t*)0x7fff001fef7f = t578;
    *(uint8_t*)0x7fff001fef7e = t579;
    *(uint8_t*)0x7fff001fef7d = t580;
    *(uint8_t*)0x7fff001fef7c = t581;
    *(uint8_t*)0x7fff001fef7b = t582;
    *(uint8_t*)0x7fff001fef7a = t583;
    *(uint8_t*)0x7fff001fef79 = t584;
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
    *(uint8_t*)0x7fff001fefbf = t585;
    *(uint8_t*)0x7fff001fefbe = t586;
    *(uint8_t*)0x7fff001fefbd = t587;
    *(uint8_t*)0x7fff001fefbc = t588;
    *(uint8_t*)0x7fff001fefbb = t589;
    *(uint8_t*)0x7fff001fefba = t590;
    *(uint8_t*)0x7fff001fefb9 = t591;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d7be5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181319846: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181319857: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ed1570: push rbp
    *(uint8_t*)0x7fff001fee37 = t585;
    *(uint8_t*)0x7fff001fee36 = t586;
    *(uint8_t*)0x7fff001fee35 = t587;
    *(uint8_t*)0x7fff001fee34 = t588;
    *(uint8_t*)0x7fff001fee33 = t589;
    *(uint8_t*)0x7fff001fee32 = t590;
    *(uint8_t*)0x7fff001fee31 = t591;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ed1588: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v2794;

    // 0x180ed15b8: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x1;
    *(uint8_t*)0x7fff001feb9b = 0x7f;
    *(uint8_t*)0x7fff001feb9a = 0xff;
    *(uint8_t*)0x7fff001feb99 = 0xb6;
    *(uint64_t*)0x7fff001feb98 = v2792;

    // 0x180ed15d0: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2820;

    // 0x180ed15e3: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xdfd46918a3f9d64a;

    // 0x180ed15ea: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v2898;

    // 0x180ed15fb: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x4662c700985f2cc6;

    // 0x180ed1602: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2928;

    // 0x180ed1613: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x4662c700985f2cc5;

    // 0x180ed1619: mov byte ptr [rbp - 0x49], dl
    *(uint8_t*)0x7fff001fede7 = 0x0;

    // 0x180ed165c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3039;

    // 0x180ed169a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3104;

    // 0x180ed16bb: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3142;

    // 0x180ed170e: mov qword ptr [rbp - 0x288], rbx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x7f;
    *(uint8_t*)0x7fff001febac = 0xff;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x1f;
    *(uint8_t*)0x7fff001feba9 = 0xf0;
    *(uint64_t*)0x7fff001feba8 = v3224;

    // 0x180ed171f: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3239;

    // 0x180ed1739: mov qword ptr [rbp - 0x260], rbx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x2;
    *(uint64_t*)0x7fff001febd0 = v3276;

    // 0x180ed1767: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x7b;
    *(uint8_t*)0x7fff001fecf6 = 0x4f;
    *(uint8_t*)0x7fff001fecf5 = 0xcf;
    *(uint8_t*)0x7fff001fecf4 = 0x3b;
    *(uint8_t*)0x7fff001fecf3 = 0xd8;
    *(uint8_t*)0x7fff001fecf2 = 0xd4;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v2807;

    // 0x180ed1779: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t592;
    *(uint8_t*)0x7fff001fec96 = t593;
    *(uint8_t*)0x7fff001fec95 = t594;
    *(uint8_t*)0x7fff001fec94 = t595;
    *(uint8_t*)0x7fff001fec93 = t596;
    *(uint8_t*)0x7fff001fec92 = t597;
    *(uint8_t*)0x7fff001fec91 = t598;
    *(uint64_t*)0x7fff001fec90 = v3347;

    // 0x180ed1799: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3382;

    // 0x180ed17a9: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3403;

    // 0x180ed17b5: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3420;

    // 0x180ed17bd: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3435;

    // 0x180ed17c5: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v3450;

    // 0x180ed17ea: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x7f;
    *(uint8_t*)0x7fff001feb2c = 0xff;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x1f;
    *(uint8_t*)0x7fff001feb29 = 0xf0;
    *(uint64_t*)0x7fff001feb28 = v3491;

    // 0x180ed17f5: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v3510;

    // 0x180ed1803: mov qword ptr [rbp - 0x2f8], rsi
    *(uint8_t*)0x7fff001feb3f = t599;
    *(uint8_t*)0x7fff001feb3e = t600;
    *(uint8_t*)0x7fff001feb3d = t601;
    *(uint8_t*)0x7fff001feb3c = t602;
    *(uint8_t*)0x7fff001feb3b = t603;
    *(uint8_t*)0x7fff001feb3a = t604;
    *(uint8_t*)0x7fff001feb39 = t605;
    *(uint64_t*)0x7fff001feb38 = v3529;

    // 0x180ed181d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3552;

    // 0x180ed1832: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed183b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3574;

    // 0x180ed1853: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v3646;

    // 0x180ed1867: mov dword ptr [rbp - 0x230], eax
    *(uint8_t*)0x7fff001fec03 = 0x7c;
    *(uint8_t*)0x7fff001fec02 = 0x55;
    *(uint8_t*)0x7fff001fec01 = 0x60;
    *(uint8_t*)0x7fff001fec00 = 0x36;
    *(uint32_t*)0x7fff001fec00 = 0x7c556036;

    // 0x180ed1874: cmp rcx, rbx
    *(bytes<0>*)<sym> = v3689;

    // 0x180ed1884: mov qword ptr [rbp - 0x290], rdx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x6e;
    *(uint8_t*)0x7fff001feba5 = 0x49;
    *(uint8_t*)0x7fff001feba4 = 0xe0;
    *(uint8_t*)0x7fff001feba3 = 0x15;
    *(uint8_t*)0x7fff001feba2 = 0x70;
    *(uint8_t*)0x7fff001feba1 = 0xfd;
    *(uint64_t*)0x7fff001feba0 = v3716;

    // 0x180ed1890: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t606;
    *(uint8_t*)0x7fff001fec56 = t607;
    *(uint8_t*)0x7fff001fec55 = t608;
    *(uint8_t*)0x7fff001fec54 = t609;
    *(uint8_t*)0x7fff001fec53 = t610;
    *(uint8_t*)0x7fff001fec52 = t611;
    *(uint8_t*)0x7fff001fec51 = t612;
    *(uint64_t*)0x7fff001fec50 = v3729;

    // 0x180ed189c: mov qword ptr [rbp - 0x370], rdx
    *(uint8_t*)0x7fff001feac7 = t613;
    *(uint8_t*)0x7fff001feac6 = t614;
    *(uint8_t*)0x7fff001feac5 = t615;
    *(uint8_t*)0x7fff001feac4 = t616;
    *(uint8_t*)0x7fff001feac3 = t617;
    *(uint8_t*)0x7fff001feac2 = t618;
    *(uint8_t*)0x7fff001feac1 = t619;
    *(uint64_t*)0x7fff001feac0 = v3742;

    // 0x180ed18a8: mov qword ptr [rbp - 0x378], rdx
    *(uint8_t*)0x7fff001feabf = t620;
    *(uint8_t*)0x7fff001feabe = t621;
    *(uint8_t*)0x7fff001feabd = t622;
    *(uint8_t*)0x7fff001feabc = t623;
    *(uint8_t*)0x7fff001feabb = t624;
    *(uint8_t*)0x7fff001feaba = t625;
    *(uint8_t*)0x7fff001feab9 = t626;
    *(uint64_t*)0x7fff001feab8 = v3755;

    // 0x180ed18b7: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feab7 = t627;
    *(uint8_t*)0x7fff001feab6 = t628;
    *(uint8_t*)0x7fff001feab5 = t629;
    *(uint8_t*)0x7fff001feab4 = t630;
    *(uint8_t*)0x7fff001feab3 = t631;
    *(uint8_t*)0x7fff001feab2 = t632;
    *(uint8_t*)0x7fff001feab1 = t633;
    *(uint64_t*)0x7fff001feab0 = v3768;

    // 0x180ed18c6: mov qword ptr [rbp - 0x388], rdx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v3781;

    // 0x180ed18d5: mov qword ptr [rbp - 0x390], rdx
    *(uint8_t*)0x7fff001feaa7 = t634;
    *(uint8_t*)0x7fff001feaa6 = t635;
    *(uint8_t*)0x7fff001feaa5 = t636;
    *(uint8_t*)0x7fff001feaa4 = t637;
    *(uint8_t*)0x7fff001feaa3 = t638;
    *(uint8_t*)0x7fff001feaa2 = t639;
    *(uint8_t*)0x7fff001feaa1 = t640;
    *(uint64_t*)0x7fff001feaa0 = v3794;

    // 0x180ed18e4: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = t641;
    *(uint8_t*)0x7fff001febb6 = t642;
    *(uint8_t*)0x7fff001febb5 = t643;
    *(uint8_t*)0x7fff001febb4 = t644;
    *(uint8_t*)0x7fff001febb3 = t645;
    *(uint8_t*)0x7fff001febb2 = t646;
    *(uint8_t*)0x7fff001febb1 = t647;
    *(uint64_t*)0x7fff001febb0 = v3807;

    // 0x180ed18f3: mov qword ptr [rbp - 0x278], rdx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x60;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x4;
    *(uint64_t*)0x7fff001febb8 = v3820;

    // 0x180ed1902: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = t648;
    *(uint8_t*)0x7fff001febc6 = t649;
    *(uint8_t*)0x7fff001febc5 = t650;
    *(uint8_t*)0x7fff001febc4 = t651;
    *(uint8_t*)0x7fff001febc3 = t652;
    *(uint8_t*)0x7fff001febc2 = t653;
    *(uint8_t*)0x7fff001febc1 = t654;
    *(uint64_t*)0x7fff001febc0 = v3833;

    // 0x180ed1911: mov qword ptr [rbp - 0x3a0], rdx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v3846;

    // 0x180ed1920: mov qword ptr [rbp - 0x398], rdx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v3859;

    // 0x180ed192f: mov qword ptr [rbp - 0x3b0], rdx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v3872;

    // 0x180ed1944: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v3887;

    // 0x180ed1975: mov qword ptr [rbp - 0x350], rsi
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v3958;

    // 0x180ed19ce: mov dword ptr [rbp - 0x220], eax
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x180ed19e1: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4109;

    // 0x180ed1a0a: mov dword ptr [rbp - 0x180], eax
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x180ed1a16: cmp r11w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1a22: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4203;

    // 0x180ed1a2d: mov qword ptr [rbp - 0x3a8], r12
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x7f;
    *(uint8_t*)0x7fff001fea8c = 0xff;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x1f;
    *(uint8_t*)0x7fff001fea89 = 0xee;
    *(uint64_t*)0x7fff001fea88 = v2673;

    // 0x180ed1a40: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1a53: cmp si, di
    *(bytes<0>*)<sym> = 0x740;

    // 0x180ed1a6e: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1a8b: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v4378;

    // 0x180ed1a92: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3925;

    // 0x180ed1a9e: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4409;

    // 0x180ed1aa5: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3927;

    // 0x180ed1ab2: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v4440;

    // 0x180ed1abe: mov dword ptr [rbp - 0x224], edx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint32_t*)0x7fff001fec0c = 0x0;

    // 0x180ed1aca: mov dword ptr [rbp - 0x218], ecx
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x180ed1ad5: mov dword ptr [rbp - 0x22c], edx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint32_t*)0x7fff001fec04 = 0x0;

    // 0x180ed1aed: cmp word ptr [rbp - 0x84], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1afd: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1b17: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1b26: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1b49: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1b58: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1b61: cmp di, ax
    *(bytes<0>*)<sym> = 0x21d;

    // 0x180ed1b73: mov qword ptr [rbp - 0x318], r9
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v4770;

    // 0x180ed1b88: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v4792;

    // 0x180ed1ba7: cmp rsi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1c18: mov qword ptr [rbp - 0x340], rdi
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v4959;

    // 0x180ed1c2f: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x180ed1c3c: mov dword ptr [rbp - 0x170], ecx
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x180ed1c7e: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5089;

    // 0x180ed1c8b: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4998;

    // 0x180ed1c97: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5138;

    // 0x180ed1c9e: mov dword ptr [rbp - 0x21c], eax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x180ed1cc4: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1cde: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1ce7: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5270;

    // 0x180ed1cee: cmp bx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1d06: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5328;

    // 0x180ed1d13: cmp r13w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1d30: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v5416;

    // 0x180ed1d41: mov dword ptr [rbp - 0x110], edx
    *(uint32_t*)0x7fff001fed20 = 0x7aa;

    // 0x180ed1d4a: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v4976;

    // 0x180ed1d58: mov qword ptr [rbp - 0x248], r11
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v5472;

    // 0x180ed1d6a: mov qword ptr [rbp - 0x258], r10
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v5494;

    // 0x180ed1d76: mov dword ptr [rbp - 0x214], esi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x180ed1d83: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v5530;

    // 0x180ed1d8e: cmp word ptr [rbp - 0xc8], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1da2: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1db4: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1dc3: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1de4: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1dec: test dword ptr [rbp - 0x80], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1e18: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1e24: cmp word ptr [rbp - 0x110], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1e3b: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v5867;

    // 0x180ed1e50: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v5889;

    // 0x180ed1e6f: cmp rdx, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v5913;

    // 0x180ed1eb8: mov qword ptr [rbp - 0x348], rdx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v6009;

    // 0x180ed1ed4: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5965;

    // 0x180ed1f13: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v6143;

    // 0x180ed1f2b: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6176;

    // 0x180ed1f32: mov dword ptr [rbp - 0x20c], ecx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint32_t*)0x7fff001fec24 = 0x0;

    // 0x180ed1f46: mov dword ptr [rbp - 0x1c8], edi
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x180ed1f51: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1f5c: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v6266;

    // 0x180ed1f77: cmp r10w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1f89: cmp r8w, r10w
    *(bytes<0>*)<sym> = 0x177;

    // 0x180ed1f9e: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed1fbb: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v6426;

    // 0x180ed1fc5: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v5997;

    // 0x180ed1fce: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v6459;

    // 0x180ed1fdf: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v6481;

    // 0x180ed1feb: mov dword ptr [rbp - 0x208], ebx
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x180ed2013: cmp r9w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2024: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed203c: cmp r9w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed204a: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2069: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2078: cmp r14w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2081: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x22d;

    // 0x180ed20db: mov qword ptr [rbp - 0x2e8], rdi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v6856;

    // 0x180ed20f0: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v6878;

    // 0x180ed2102: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x2;
    *(uint64_t*)0x7fff001feb00 = v6896;

    // 0x180ed2121: cmp rcx, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v6919;

    // 0x180ed2155: imul edx, eax
    *(bytes<0>*)<sym> = t655;

    // 0x180ed217d: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v7043;

    // 0x180ed218f: and edx, eax
    *(bytes<0>*)<sym> = t656;

    // 0x180ed2194: and eax, 0x1c2
    *(bytes<0>*)<sym> = t657;

    // 0x180ed2199: add eax, eax
    *(bytes<0>*)<sym> = t658;

    // 0x180ed219b: neg eax
    *(bytes<0>*)<sym> = t659;

    // 0x180ed219d: lea esi, [r8 + rax]
    *(bytes<0>*)<sym> = t660;

    // 0x180ed21a1: add esi, 0x5c2
    *(bytes<0>*)<sym> = t661;

    // 0x180ed21ad: lea ecx, [r8 + r13]
    *(bytes<0>*)<sym> = t662;

    // 0x180ed21b6: and r8d, eax
    *(bytes<0>*)<sym> = t656;

    // 0x180ed21b9: and ecx, eax
    *(bytes<0>*)<sym> = t663;

    // 0x180ed21bb: and esi, eax
    *(bytes<0>*)<sym> = t664;

    // 0x180ed21c0: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v7002;

    // 0x180ed21cc: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v7161;

    // 0x180ed21db: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t665;
    *(uint8_t*)0x7fff001fedbe = t666;
    *(uint8_t*)0x7fff001fedbd = t667;
    *(uint8_t*)0x7fff001fedbc = t668;
    *(uint8_t*)0x7fff001fedbb = t669;
    *(uint8_t*)0x7fff001fedba = t670;
    *(uint8_t*)0x7fff001fedb9 = t671;
    *(uint64_t*)0x7fff001fedb8 = v7023;

    // 0x180ed21e2: shr edi, 0xb
    *(bytes<0>*)<sym> = t672;

    // 0x180ed21e5: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t673;
    *(uint8_t*)0x7fff001fedb6 = t674;
    *(uint8_t*)0x7fff001fedb5 = t675;
    *(uint8_t*)0x7fff001fedb4 = t676;
    *(uint8_t*)0x7fff001fedb3 = t677;
    *(uint8_t*)0x7fff001fedb2 = t678;
    *(uint8_t*)0x7fff001fedb1 = t679;
    *(uint64_t*)0x7fff001fedb0 = v7211;

    // 0x180ed21f0: mov dword ptr [rbp - 0x1c0], r10d
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x180ed21fa: shr r9d, 0xa
    *(bytes<0>*)<sym> = t680;

    // 0x180ed21fe: mov dword ptr [rbp - 0x12c], r9d
    *(uint8_t*)0x7fff001fed07 = t681;
    *(uint8_t*)0x7fff001fed06 = t682;
    *(uint8_t*)0x7fff001fed05 = t683;
    *(uint8_t*)0x7fff001fed04 = t684;
    *(uint32_t*)0x7fff001fed04 = v7247;

    // 0x180ed220b: cmp r12w, dx
    *(bytes<0>*)<sym> = t685;

    // 0x180ed2216: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed221e: mov dword ptr [rbp - 0xc0], r9d
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180ed2229: add edx, r15d
    *(bytes<0>*)<sym> = t686;

    // 0x180ed222e: and edi, eax
    *(bytes<0>*)<sym> = t687;

    // 0x180ed2230: mov dword ptr [rbp - 0x190], edi
    *(uint8_t*)0x7fff001feca3 = t688;
    *(uint8_t*)0x7fff001feca2 = t689;
    *(uint8_t*)0x7fff001feca1 = t690;
    *(uint32_t*)0x7fff001feca0 = v7323;

    // 0x180ed223f: and r14d, eax
    *(bytes<0>*)<sym> = t687;

    // 0x180ed2245: cmp ecx, r13d
    *(bytes<0>*)<sym> = t691;

    // 0x180ed224c: shr r8d, 0xa
    *(bytes<0>*)<sym> = t692;

    // 0x180ed2250: lea r13d, [r8 + rdx*2]
    *(bytes<0>*)<sym> = t693;

    // 0x180ed2257: add r11d, r12d
    *(bytes<0>*)<sym> = t694;

    // 0x180ed225a: and r13d, 0x355
    *(bytes<0>*)<sym> = t695;

    // 0x180ed2263: cmp si, cx
    *(bytes<0>*)<sym> = t696;

    // 0x180ed2269: mov dword ptr [rbp - 0x198], eax
    *(uint32_t*)0x7fff001fec98 = t697;

    // 0x180ed2274: lea edi, [r11 + rcx]
    *(bytes<0>*)<sym> = t698;

    // 0x180ed2278: mov dword ptr [rbp - 0x100], edi
    *(uint8_t*)0x7fff001fed33 = t699;
    *(uint8_t*)0x7fff001fed32 = t700;
    *(uint8_t*)0x7fff001fed31 = t701;
    *(uint32_t*)0x7fff001fed30 = v7437;

    // 0x180ed227e: sub edi, eax
    *(bytes<0>*)<sym> = t702;

    // 0x180ed2280: sub edi, r13d
    *(bytes<0>*)<sym> = t703;

    // 0x180ed2285: shl edi, 0xb
    *(bytes<0>*)<sym> = t704;

    // 0x180ed2288: or edi, esi
    *(bytes<0>*)<sym> = t705;

    // 0x180ed2295: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v7487;

    // 0x180ed22a0: shr r8d, 0x16
    *(bytes<0>*)<sym> = t706;

    // 0x180ed22a4: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t707;
    *(uint8_t*)0x7fff001fecde = t708;
    *(uint8_t*)0x7fff001fecdd = t709;
    *(uint8_t*)0x7fff001fecdc = t710;
    *(uint8_t*)0x7fff001fecdb = t711;
    *(uint8_t*)0x7fff001fecda = t712;
    *(uint8_t*)0x7fff001fecd9 = t713;
    *(uint64_t*)0x7fff001fecd8 = v7510;

    // 0x180ed22b0: mov dword ptr [rbp - 0x204], esi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x180ed22b8: shr eax, 0x15
    *(bytes<0>*)<sym> = t714;

    // 0x180ed22bb: mov dword ptr [rbp - 0x210], eax
    *(uint8_t*)0x7fff001fec23 = t715;
    *(uint8_t*)0x7fff001fec22 = t716;
    *(uint8_t*)0x7fff001fec21 = t717;
    *(uint8_t*)0x7fff001fec20 = t718;
    *(uint32_t*)0x7fff001fec20 = v7546;

    // 0x180ed22d5: and r9d, eax
    *(bytes<0>*)<sym> = t719;

    // 0x180ed22d8: and ebx, eax
    *(bytes<0>*)<sym> = t720;

    // 0x180ed22e3: cmp word ptr [rbp - 0x98], r8w
    *(bytes<0>*)<sym> = t721;

    // 0x180ed22f2: lea ecx, [r15 + rsi]
    *(bytes<0>*)<sym> = t722;

    // 0x180ed22f8: test ecx, 0x7ff
    *(bytes<0>*)<sym> = t723;

    // 0x180ed2302: and esi, r15d
    *(bytes<0>*)<sym> = t724;

    // 0x180ed2305: or esi, eax
    *(bytes<0>*)<sym> = t725;

    // 0x180ed2307: add esi, edx
    *(bytes<0>*)<sym> = t726;

    // 0x180ed2310: cmp r9d, ecx
    *(bytes<0>*)<sym> = t727;

    // 0x180ed2318: test r11d, 0x7ff
    *(bytes<0>*)<sym> = t728;

    // 0x180ed2322: and ecx, r12d
    *(bytes<0>*)<sym> = t729;

    // 0x180ed2325: or ecx, eax
    *(bytes<0>*)<sym> = t730;

    // 0x180ed2329: cmp r14w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed233f: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2350: shr r14d, 0xa
    *(bytes<0>*)<sym> = t731;

    // 0x180ed2354: lea eax, [r14 + rsi*2]
    *(bytes<0>*)<sym> = t732;

    // 0x180ed2358: and eax, 0x265
    *(bytes<0>*)<sym> = t733;

    // 0x180ed235f: cmp bx, r9w
    *(bytes<0>*)<sym> = t734;

    // 0x180ed2366: mov r8d, dword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = t697;

    // 0x180ed236d: add r13d, r8d
    *(bytes<0>*)<sym> = t735;

    // 0x180ed2370: neg r13d
    *(bytes<0>*)<sym> = t736;

    // 0x180ed2375: test r13d, 0x7ff
    *(bytes<0>*)<sym> = t737;

    // 0x180ed237f: and ebx, r8d
    *(bytes<0>*)<sym> = t738;

    // 0x180ed2382: or ebx, edx
    *(bytes<0>*)<sym> = t739;

    // 0x180ed2384: add ebx, eax
    *(bytes<0>*)<sym> = t740;

    // 0x180ed2386: add esi, ecx
    *(bytes<0>*)<sym> = t741;

    // 0x180ed2388: sub esi, ebx
    *(bytes<0>*)<sym> = t742;

    // 0x180ed238a: shl esi, 0x16
    *(bytes<0>*)<sym> = t743;

    // 0x180ed2392: and edi, eax
    *(bytes<0>*)<sym> = t744;

    // 0x180ed239b: sub edi, r10d
    *(bytes<0>*)<sym> = t745;

    // 0x180ed239e: lea r14d, [rsi + rdi]
    *(bytes<0>*)<sym> = t746;

    // 0x180ed23a2: add r14d, 0xcc800000
    *(bytes<0>*)<sym> = t747;

    // 0x180ed244b: add r14d, r10d
    *(bytes<0>*)<sym> = t748;

    // 0x180ed244e: mov dword ptr [rbp - 0x228], r14d
    *(uint8_t*)0x7fff001fec0b = t749;
    *(uint8_t*)0x7fff001fec0a = t750;
    *(uint8_t*)0x7fff001fec09 = t751;
    *(uint8_t*)0x7fff001fec08 = t752;
    *(uint32_t*)0x7fff001fec08 = v8099;

    // 0x180ed2470: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v8142;

    // 0x180ed2484: mov qword ptr [rbp - 0x320], rbx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v7983;

    // 0x180ed24aa: mov qword ptr [rbp - 0x328], r10
    *(uint8_t*)0x7fff001feb0f = 0x1d;
    *(uint8_t*)0x7fff001feb0e = 0xc;
    *(uint8_t*)0x7fff001feb0d = 0x91;
    *(uint8_t*)0x7fff001feb0c = 0x3c;
    *(uint8_t*)0x7fff001feb0b = 0x1c;
    *(uint8_t*)0x7fff001feb0a = 0xa6;
    *(uint8_t*)0x7fff001feb09 = 0xc5;
    *(uint64_t*)0x7fff001feb08 = v8124;

    // 0x180ed24c6: mov qword ptr [rbp - 0x360], rdx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v8251;

    // 0x180ed2510: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2517: mov qword ptr [rbp - 0x358], rdi
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v8355;

    // 0x180ed252b: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v8372;

    // 0x180ed256e: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = 0x2c;
    *(uint8_t*)0x7fff001feb56 = 0x4f;
    *(uint8_t*)0x7fff001feb55 = 0x56;
    *(uint8_t*)0x7fff001feb54 = 0x96;
    *(uint8_t*)0x7fff001feb53 = 0xc2;
    *(uint8_t*)0x7fff001feb52 = 0x36;
    *(uint8_t*)0x7fff001feb51 = 0xc2;
    *(uint64_t*)0x7fff001feb50 = v8447;

    // 0x180ed2593: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0xd3;
    *(uint8_t*)0x7fff001feb6e = 0xb1;
    *(uint8_t*)0x7fff001feb6d = 0x29;
    *(uint8_t*)0x7fff001feb6c = 0x68;
    *(uint8_t*)0x7fff001feb6b = 0x3d;
    *(uint8_t*)0x7fff001feb6a = 0xe9;
    *(uint8_t*)0x7fff001feb69 = 0x2d;
    *(uint64_t*)0x7fff001feb68 = v8486;

    // 0x180ed25af: cmp rcx, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v8509;

    // 0x180ed2625: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = t753;
    *(uint8_t*)0x7fff001feb5e = t754;
    *(uint8_t*)0x7fff001feb5d = t755;
    *(uint8_t*)0x7fff001feb5c = t756;
    *(uint8_t*)0x7fff001feb5b = t757;
    *(uint8_t*)0x7fff001feb5a = t758;
    *(uint8_t*)0x7fff001feb59 = t759;
    *(uint64_t*)0x7fff001feb58 = v8651;

    // 0x180ed2633: mov qword ptr [rbp - 0x2d0], rbx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v8678;

    // 0x180ed2641: cmp rax, 0x24
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed265c: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v8737;

    // 0x180ed26a4: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8828;

    // 0x180ed26b2: mov dword ptr [rbp - 0x128], edx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x180ed26d9: mov qword ptr [rbp - 0x1b8], rsi
    *(uint64_t*)0x7fff001fec78 = v8905;

    // 0x180ed26e4: mov dword ptr [rbp - 0x1b0], r10d
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x180ed2712: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9012;

    // 0x180ed272d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9071;

    // 0x180ed274d: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v9142;

    // 0x180ed276f: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = t760;
    *(uint8_t*)0x7fff001feca6 = t761;
    *(uint8_t*)0x7fff001feca5 = t762;
    *(uint8_t*)0x7fff001feca4 = t763;
    *(uint8_t*)0x7fff001feca3 = t669;
    *(uint8_t*)0x7fff001feca2 = t670;
    *(uint8_t*)0x7fff001feca1 = t671;
    *(uint64_t*)0x7fff001feca0 = v9207;

    // 0x180ed2808: shr eax, 0x1f
    *(bytes<0>*)<sym> = t764;

    // 0x180ed283d: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v9638;

    // 0x180ed287f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9702;

    // 0x180ed2883: and dword ptr [rbp - 0x100], edx
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180ed288f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9734;

    // 0x180ed28a2: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v9766;

    // 0x180ed28a9: and esi, edx
    *(bytes<0>*)<sym> = t656;

    // 0x180ed28ab: mov dword ptr [rbp - 0xf8], esi
    *(uint8_t*)0x7fff001fed3b = t765;
    *(uint8_t*)0x7fff001fed3a = t766;
    *(uint8_t*)0x7fff001fed39 = t767;
    *(uint32_t*)0x7fff001fed38 = v9784;

    // 0x180ed28b4: mov dword ptr [rbp - 0xf0], r15d
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x180ed28be: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9813;

    // 0x180ed28ce: and ecx, edx
    *(bytes<0>*)<sym> = t656;

    // 0x180ed28d0: mov dword ptr [rbp - 0x188], ecx
    *(uint8_t*)0x7fff001fecab = t768;
    *(uint8_t*)0x7fff001fecaa = t769;
    *(uint8_t*)0x7fff001feca9 = t770;
    *(uint32_t*)0x7fff001feca8 = v9835;

    // 0x180ed28d8: lea edx, [rax + 8]
    *(bytes<0>*)<sym> = t771;

    // 0x180ed28dd: cmp al, 0x1f
    *(bytes<0>*)<sym> = t772;

    // 0x180ed28e2: cmp al, dl
    *(bytes<0>*)<sym> = t773;

    // 0x180ed28ec: mov byte ptr [rbp - 0x128], cl
    *(uint8_t*)0x7fff001fed08 = t774;
    *(uint8_t*)0x7fff001fed08 = t774;

    // 0x180ed28f9: and edx, ecx
    *(bytes<0>*)<sym> = t775;

    // 0x180ed28fb: add edx, edx
    *(bytes<0>*)<sym> = t776;

    // 0x180ed2902: lea eax, [rdi + rcx]
    *(bytes<0>*)<sym> = t777;

    // 0x180ed2907: sub eax, edx
    *(bytes<0>*)<sym> = t778;

    // 0x180ed2938: and esi, eax
    *(bytes<0>*)<sym> = t779;

    // 0x180ed293a: mov dword ptr [rbp - 0x138], esi
    *(uint8_t*)0x7fff001fecfb = t780;
    *(uint8_t*)0x7fff001fecfa = t781;
    *(uint8_t*)0x7fff001fecf9 = t782;
    *(uint32_t*)0x7fff001fecf8 = v9999;

    // 0x180ed2940: and ecx, eax
    *(bytes<0>*)<sym> = t783;

    // 0x180ed2942: mov dword ptr [rbp - 0x1a8], ecx
    *(uint8_t*)0x7fff001fec8b = t784;
    *(uint8_t*)0x7fff001fec8a = t785;
    *(uint8_t*)0x7fff001fec89 = t786;
    *(uint32_t*)0x7fff001fec88 = v10014;

    // 0x180ed295c: cmp word ptr [rbp - 0x68], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2968: cmp word ptr [rbp - 0x148], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed297b: cmp dx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2985: cmp word ptr [rbp - 0xe0], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2998: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed29a2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v10158;

    // 0x180ed29ba: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10068;

    // 0x180ed29d3: mov qword ptr [rbp - 0x2b0], rdx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v10226;

    // 0x180ed29ec: mov dword ptr [rbp - 0x1f4], eax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x180ed29f6: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v10272;

    // 0x180ed2a06: cmp word ptr [rbp - 0xd0], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2a16: cmp word ptr [rbp - 0x10], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2a1e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10331;

    // 0x180ed2a55: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v10406;

    // 0x180ed2a66: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10427;

    // 0x180ed2a74: mov dword ptr [rbp - 0x1ec], ecx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x180ed2a7c: mov dword ptr [rbp - 0x200], esi
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x180ed2a84: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v10476;

    // 0x180ed2a91: cmp cx, word ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2aa0: cmp cx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2aa7: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v10535;

    // 0x180ed2ae2: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v10247;

    // 0x180ed2b01: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v10658;

    // 0x180ed2b10: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v10679;

    // 0x180ed2b1d: mov dword ptr [rbp - 0x1f0], eax
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x180ed2b25: mov dword ptr [rbp - 0x1fc], ecx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x180ed2b31: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v10730;

    // 0x180ed2b40: cmp word ptr [rbp - 0x170], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2b4a: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x180ed2b59: cmp r10w, word ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2b64: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v10791;

    // 0x180ed2bb8: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint64_t*)0x7fff001fece8 = v10909;

    // 0x180ed2bc6: mov dword ptr [rbp - 0x1e8], eax
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x180ed2bce: mov dword ptr [rbp - 0x124], ebx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x180ed2bd7: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v10958;

    // 0x180ed2be7: cmp si, word ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t787;

    // 0x180ed2bf1: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = t788;

    // 0x180ed2bf9: cmp si, word ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2c03: mov dword ptr [rbp - 0x178], eax
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x180ed2c87: mov dword ptr [rbp - 0x1e4], edi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x180ed2c8f: mov dword ptr [rbp - 0x1f8], edx
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x180ed2ca0: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11220;

    // 0x180ed2cf8: add r15d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t789;

    // 0x180ed2d10: and eax, r14d
    *(bytes<0>*)<sym> = t790;

    // 0x180ed2d13: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = t791;
    *(uint8_t*)0x7fff001fed92 = t792;
    *(uint8_t*)0x7fff001fed91 = t793;
    *(uint32_t*)0x7fff001fed90 = v11403;

    // 0x180ed2d21: cmp dword ptr [rbp - 0x138], r14d
    *(bytes<0>*)<sym> = t794;

    // 0x180ed2d2b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11435;

    // 0x180ed2d3b: cmp r14w, word ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2d46: mov dword ptr [rbp - 0x1d0], eax
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x180ed2da9: mov dword ptr [rbp - 0xe8], edi
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x180ed2db7: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11655;

    // 0x180ed2dc0: mov dword ptr [rbp - 0x148], ecx
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x180ed2dcc: and eax, edx
    *(bytes<0>*)<sym> = t790;

    // 0x180ed2dd4: mov dword ptr [rbp - 0xf8], eax
    *(uint8_t*)0x7fff001fed3b = t795;
    *(uint8_t*)0x7fff001fed3a = t796;
    *(uint8_t*)0x7fff001fed39 = t797;
    *(uint32_t*)0x7fff001fed38 = v11698;

    // 0x180ed2de2: cmp dx, word ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t798;

    // 0x180ed2dec: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = t799;
    *(uint32_t*)0x7fff001fed00 = t800;

    // 0x180ed2df5: shr esi, 0xa
    *(bytes<0>*)<sym> = t801;

    // 0x180ed2df8: lea edi, [rsi + r15*2]
    *(bytes<0>*)<sym> = t802;

    // 0x180ed2dfc: mov dword ptr [rbp - 0x138], edi
    *(uint8_t*)0x7fff001fecfb = t803;
    *(uint8_t*)0x7fff001fecfa = t804;
    *(uint8_t*)0x7fff001fecf9 = t805;
    *(uint32_t*)0x7fff001fecf8 = v11751;

    // 0x180ed2e07: and edi, esi
    *(bytes<0>*)<sym> = t806;

    // 0x180ed2e09: mov dword ptr [rbp - 0x12c], edi
    *(uint8_t*)0x7fff001fed07 = t807;
    *(uint8_t*)0x7fff001fed06 = t808;
    *(uint8_t*)0x7fff001fed05 = t809;
    *(uint8_t*)0x7fff001fed04 = t810;
    *(uint32_t*)0x7fff001fed04 = v11763;

    // 0x180ed2e16: add ecx, r15d
    *(bytes<0>*)<sym> = t811;

    // 0x180ed2e19: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t812;
    *(uint8_t*)0x7fff001fec76 = t813;
    *(uint8_t*)0x7fff001fec75 = t814;
    *(uint8_t*)0x7fff001fec74 = t815;
    *(uint8_t*)0x7fff001fec73 = t816;
    *(uint8_t*)0x7fff001fec72 = t817;
    *(uint8_t*)0x7fff001fec71 = t818;
    *(uint64_t*)0x7fff001fec70 = v11781;

    // 0x180ed2e25: add esi, ecx
    *(bytes<0>*)<sym> = t819;

    // 0x180ed2e29: sub esi, eax
    *(bytes<0>*)<sym> = t820;

    // 0x180ed2e2b: sub esi, edi
    *(bytes<0>*)<sym> = t821;

    // 0x180ed2e2f: shl esi, 0xb
    *(bytes<0>*)<sym> = t822;

    // 0x180ed2e32: or esi, edx
    *(bytes<0>*)<sym> = t823;

    // 0x180ed2e34: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = t824;
    *(uint8_t*)0x7fff001fec8e = t825;
    *(uint8_t*)0x7fff001fec8d = t826;
    *(uint8_t*)0x7fff001fec8c = t827;
    *(uint8_t*)0x7fff001fec8b = t828;
    *(uint8_t*)0x7fff001fec8a = t829;
    *(uint8_t*)0x7fff001fec89 = t830;
    *(uint64_t*)0x7fff001fec88 = v11842;

    // 0x180ed2e77: and ecx, r10d
    *(bytes<0>*)<sym> = t831;

    // 0x180ed2e7a: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = t832;
    *(uint8_t*)0x7fff001fed62 = t833;
    *(uint8_t*)0x7fff001fed61 = t834;
    *(uint32_t*)0x7fff001fed60 = v11917;

    // 0x180ed2e80: and eax, r10d
    *(bytes<0>*)<sym> = t835;

    // 0x180ed2e83: mov dword ptr [rbp - 0x1d8], eax
    *(uint8_t*)0x7fff001fec5b = t836;
    *(uint8_t*)0x7fff001fec5a = t837;
    *(uint8_t*)0x7fff001fec59 = t838;
    *(uint32_t*)0x7fff001fec58 = v11932;

    // 0x180ed2e8c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v11947;

    // 0x180ed2e93: mov dword ptr [rbp - 0x108], r9d
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180ed2ea2: cmp word ptr [rbp - 0x84], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2ebe: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2ed4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12024;

    // 0x180ed2ee1: cmp word ptr [rbp - 0x20c], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2ef9: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2f17: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2f30: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2f5d: test dword ptr [rbp - 0x200], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2f78: cmp si, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2f8c: cmp word ptr [rbp - 0xc8], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2fa4: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2fc2: cmp word ptr [rbp - 0x220], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2fd6: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2ff4: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed2ffd: test dword ptr [rbp - 0x1fc], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed300f: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x180ed3046: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed3060: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed306d: cmp ax, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed3076: test dword ptr [rbp - 0x124], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed3088: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180ed3092: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12638;

    // 0x180ed30b8: mov dword ptr [rbp - 0xd8], r14d
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x180ed30e0: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180ed30eb: cmp word ptr [rbp - 0x21c], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed3100: test r11d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed310e: mov dword ptr [rbp - 0xc8], edx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180ed3116: cmp word ptr [rbp - 0x100], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed3135: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff047 = t839;
    *(uint8_t*)0x7fff001ff046 = t840;
    *(uint8_t*)0x7fff001ff045 = t841;
    *(uint8_t*)0x7fff001ff044 = t842;
    *(uint8_t*)0x7fff001ff043 = t843;
    *(uint8_t*)0x7fff001ff042 = t844;
    *(uint8_t*)0x7fff001ff041 = t845;
    *(uint64_t*)0x7fff001ff040 = v12859;

    // 0x180ed313b: test dword ptr [rbp - 0x1f8], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed317f: mov dword ptr [rbp - 0x68], r10d
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180ed31ad: mov edx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t788;

    // 0x180ed31b3: add eax, edx
    *(bytes<0>*)<sym> = t846;

    // 0x180ed31b7: test eax, 0x7ff
    *(bytes<0>*)<sym> = t847;

    // 0x180ed31bf: and ecx, edx
    *(bytes<0>*)<sym> = t848;

    // 0x180ed31ca: cmp ax, word ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t849;

    // 0x180ed31ed: or edi, ecx
    *(bytes<0>*)<sym> = t850;

    // 0x180ed31ef: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = t851;
    *(uint8_t*)0x7fff001fedb2 = t852;
    *(uint8_t*)0x7fff001fedb1 = t853;
    *(uint32_t*)0x7fff001fedb0 = v13127;

    // 0x180ed31f5: cmp ax, word ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed3203: test dword ptr [rbp - 0x18], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed32d4: add ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t854;

    // 0x180ed32e2: test dword ptr [rbp - 0x1c0], 0x7ff
    *(bytes<0>*)<sym> = t855;

    // 0x180ed32ef: and eax, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t856;

    // 0x180ed32fc: cmp dword ptr [rbp - 0xd0], ecx
    *(bytes<0>*)<sym> = t857;

    // 0x180ed3305: or edx, eax
    *(bytes<0>*)<sym> = t858;

    // 0x180ed3310: cmp r11w, word ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed331d: test dword ptr [rbp - 0x148], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ed338d: shr eax, 0xa
    *(bytes<0>*)<sym> = t859;

    // 0x180ed3390: lea eax, [rax + rsi*2]
    *(bytes<0>*)<sym> = t860;

    // 0x180ed3393: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = t861;
    *(uint8_t*)0x7fff001fee0a = t862;
    *(uint8_t*)0x7fff001fee09 = t863;
    *(uint32_t*)0x7fff001fee08 = v13798;

    // 0x180ed3399: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t864;
    *(uint8_t*)0x7fff001fecde = t865;
    *(uint8_t*)0x7fff001fecdd = t866;
    *(uint8_t*)0x7fff001fecdc = t867;
    *(uint8_t*)0x7fff001fecdb = t868;
    *(uint8_t*)0x7fff001fecda = t869;
    *(uint8_t*)0x7fff001fecd9 = t870;
    *(uint64_t*)0x7fff001fecd8 = v13780;

    // 0x180ed33a5: and eax, ecx
    *(bytes<0>*)<sym> = t871;

    // 0x180ed33a9: mov esi, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t800;

    // 0x180ed33bb: and ecx, esi
    *(bytes<0>*)<sym> = t872;

    // 0x180ed33c5: cmp di, word ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t873;

    // 0x180ed33d0: or esi, ecx
    *(bytes<0>*)<sym> = t874;

    // 0x180ed33d2: add esi, eax
    *(bytes<0>*)<sym> = t875;

    // 0x180ed33d4: add edx, r8d
    *(bytes<0>*)<sym> = t876;

    // 0x180ed33d7: sub edx, esi
    *(bytes<0>*)<sym> = t877;

    // 0x180ed33d9: shl edx, 0x16
    *(bytes<0>*)<sym> = t878;

    // 0x180ed33e8: and r11d, eax
    *(bytes<0>*)<sym> = t879;

    // 0x180ed33eb: or r11d, edx
    *(bytes<0>*)<sym> = t880;

    // 0x180ed33f3: add r11d, eax
    *(bytes<0>*)<sym> = t881;

    // 0x180ed33fc: shr r11d, cl
    *(bytes<0>*)<sym> = t882;

    // 0x180ed3406: lea edi, [r11 + rax]
    *(bytes<0>*)<sym> = t883;

    // 0x180ed340a: and eax, r11d
    *(bytes<0>*)<sym> = t884;

    // 0x180ed340d: add eax, eax
    *(bytes<0>*)<sym> = t885;

    // 0x180ed3414: sub edi, ecx
    *(bytes<0>*)<sym> = t886;

    // 0x180ed3419: shr ecx, 0xa
    *(bytes<0>*)<sym> = t887;

    // 0x180ed341c: and ecx, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t888;

    // 0x180ed3427: and eax, edx
    *(bytes<0>*)<sym> = t889;

    // 0x180ed342e: and esi, edi
    *(bytes<0>*)<sym> = t890;

    // 0x180ed3430: add esi, esi
    *(bytes<0>*)<sym> = t891;

    // 0x180ed3432: neg esi
    *(bytes<0>*)<sym> = t892;

    // 0x180ed3434: lea r12d, [rdi + rsi]
    *(bytes<0>*)<sym> = t893;

    // 0x180ed3438: add r12d, 0x504
    *(bytes<0>*)<sym> = t894;

    // 0x180ed3445: lea r8d, [rdi + r14]
    *(bytes<0>*)<sym> = t895;

    // 0x180ed344c: and r9d, edx
    *(bytes<0>*)<sym> = t896;

    // 0x180ed344f: and r8d, edx
    *(bytes<0>*)<sym> = t897;

    // 0x180ed3452: and r12d, edx
    *(bytes<0>*)<sym> = t898;

    // 0x180ed345d: shr r13d, 0xb
    *(bytes<0>*)<sym> = t899;

    // 0x180ed3461: add r15d, r13d
    *(bytes<0>*)<sym> = t900;

    // 0x180ed3467: cmp word ptr [rbp - 0x188], ax
    *(bytes<0>*)<sym> = t901;

    // 0x180ed3489: add r15d, r10d
    *(bytes<0>*)<sym> = t902;

    // 0x180ed348f: and edx, edi
    *(bytes<0>*)<sym> = t903;

    // 0x180ed3491: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = t904;
    *(uint8_t*)0x7fff001fedea = t905;
    *(uint8_t*)0x7fff001fede9 = t906;
    *(uint32_t*)0x7fff001fede8 = v14161;

    // 0x180ed3494: sub r15d, ecx
    *(bytes<0>*)<sym> = t907;

    // 0x180ed3499: cmp r8d, r14d
    *(bytes<0>*)<sym> = t908;

    // 0x180ed349f: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = t909;

    // 0x180ed34a4: cmp r9w, ax
    *(bytes<0>*)<sym> = t910;

    // 0x180ed34ac: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = t911;

    // 0x180ed34af: sub r15d, esi
    *(bytes<0>*)<sym> = t912;

    // 0x180ed34b2: shr r9d, 0xa
    *(bytes<0>*)<sym> = t913;

    // 0x180ed34b6: lea r9d, [r9 + r15*2]
    *(bytes<0>*)<sym> = t914;

    // 0x180ed34bf: and r9d, eax
    *(bytes<0>*)<sym> = t915;

    // 0x180ed34c2: mov dword ptr [rbp - 0x10], r9d
    *(uint8_t*)0x7fff001fee23 = t916;
    *(uint8_t*)0x7fff001fee22 = t917;
    *(uint8_t*)0x7fff001fee21 = t918;
    *(uint32_t*)0x7fff001fee20 = v14255;

    // 0x180ed34d1: and r14d, eax
    *(bytes<0>*)<sym> = t919;

    // 0x180ed34d4: add edi, edx
    *(bytes<0>*)<sym> = t920;

    // 0x180ed34d8: cmp r12w, r8w
    *(bytes<0>*)<sym> = t921;

    // 0x180ed34df: mov r8d, eax
    *(bytes<0>*)<sym> = t922;

    // 0x180ed34e2: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = t922;

    // 0x180ed34f9: shr eax, 0x16
    *(bytes<0>*)<sym> = t923;

    // 0x180ed34fc: add eax, dword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = t924;

    // 0x180ed3502: shr r11d, 0x15
    *(bytes<0>*)<sym> = t925;

    // 0x180ed3506: and r11d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t926;

    // 0x180ed350a: sub eax, r11d
    *(bytes<0>*)<sym> = t927;

    // 0x180ed3512: lea esi, [rdi + rdx]
    *(bytes<0>*)<sym> = t928;

    // 0x180ed351c: and edx, ebx
    *(bytes<0>*)<sym> = t929;

    // 0x180ed351e: sub esi, r8d
    *(bytes<0>*)<sym> = t930;

    // 0x180ed3521: sub esi, r9d
    *(bytes<0>*)<sym> = t931;

    // 0x180ed3527: and r9d, ebx
    *(bytes<0>*)<sym> = t932;

    // 0x180ed352a: shl esi, 0xb
    *(bytes<0>*)<sym> = t933;

    // 0x180ed352d: or r12d, esi
    *(bytes<0>*)<sym> = t934;

    // 0x180ed353a: cmp word ptr [rbp - 0xf8], r8w
    *(bytes<0>*)<sym> = t935;

    // 0x180ed355e: add r13d, r10d
    *(bytes<0>*)<sym> = t936;

    // 0x180ed3563: test r13d, 0x7ff
    *(bytes<0>*)<sym> = t937;

    // 0x180ed356d: and ebx, r10d
    *(bytes<0>*)<sym> = t938;

    // 0x180ed3570: or ebx, r11d
    *(bytes<0>*)<sym> = t939;

    // 0x180ed3573: add ebx, eax
    *(bytes<0>*)<sym> = t940;

    // 0x180ed3578: test edi, 0x7ff
    *(bytes<0>*)<sym> = t941;

    // 0x180ed3582: and r10d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t942;

    // 0x180ed358d: cmp edx, edi
    *(bytes<0>*)<sym> = t943;

    // 0x180ed3592: or eax, r10d
    *(bytes<0>*)<sym> = t944;

    // 0x180ed3597: cmp r14w, r8w
    *(bytes<0>*)<sym> = t945;

    // 0x180ed35b1: mov r11d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t911;

    // 0x180ed35b5: add ecx, r11d
    *(bytes<0>*)<sym> = t946;

    // 0x180ed35b8: neg ecx
    *(bytes<0>*)<sym> = t947;

    // 0x180ed35bd: test ecx, 0x7ff
    *(bytes<0>*)<sym> = t948;

    // 0x180ed35c7: and r10d, r11d
    *(bytes<0>*)<sym> = t949;

    // 0x180ed35ca: or r10d, edi
    *(bytes<0>*)<sym> = t950;

    // 0x180ed35cd: sub ebx, r10d
    *(bytes<0>*)<sym> = t951;

    // 0x180ed35d0: shr r14d, 0xa
    *(bytes<0>*)<sym> = t952;

    // 0x180ed35d4: lea ecx, [r14 + rbx*2]
    *(bytes<0>*)<sym> = t953;

    // 0x180ed35dd: and ecx, edi
    *(bytes<0>*)<sym> = t954;

    // 0x180ed35e1: cmp r9w, dx
    *(bytes<0>*)<sym> = t955;

    // 0x180ed35eb: mov r10d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t922;

    // 0x180ed35fa: and edx, r10d
    *(bytes<0>*)<sym> = t956;

    // 0x180ed35fd: or edx, edi
    *(bytes<0>*)<sym> = t957;

    // 0x180ed35ff: add edx, ecx
    *(bytes<0>*)<sym> = t958;

    // 0x180ed3601: add ebx, eax
    *(bytes<0>*)<sym> = t959;

    // 0x180ed3603: sub ebx, edx
    *(bytes<0>*)<sym> = t960;

    // 0x180ed3605: shl ebx, 0x16
    *(bytes<0>*)<sym> = t961;

    // 0x180ed360d: and esi, eax
    *(bytes<0>*)<sym> = t962;

    // 0x180ed360f: or esi, ebx
    *(bytes<0>*)<sym> = t963;

    // 0x180ed3616: add esi, eax
    *(bytes<0>*)<sym> = t964;

    // 0x180ed3618: shr esi, 0x14
    *(bytes<0>*)<sym> = t965;

    // 0x180ed3631: and edx, eax
    *(bytes<0>*)<sym> = t966;

    // 0x180ed3642: lea eax, [r11 + rdi]
    *(bytes<0>*)<sym> = t967;

    // 0x180ed364e: and r15d, ecx
    *(bytes<0>*)<sym> = t968;

    // 0x180ed3654: shr esi, 7
    *(bytes<0>*)<sym> = t969;

    // 0x180ed3657: mov ebx, r11d
    *(bytes<0>*)<sym> = t970;

    // 0x180ed365a: shr ebx, 0xb
    *(bytes<0>*)<sym> = t971;

    // 0x180ed365f: cmp r15d, edi
    *(bytes<0>*)<sym> = t972;

    // 0x180ed366b: add ebx, ecx
    *(bytes<0>*)<sym> = t973;

    // 0x180ed3672: lea r8d, [rbx + rdi]
    *(bytes<0>*)<sym> = t974;

    // 0x180ed3679: shl r8d, 4
    *(bytes<0>*)<sym> = t975;

    // 0x180ed367d: or r8d, esi
    *(bytes<0>*)<sym> = t976;

    // 0x180ed3683: lea esi, [r8 + r11]
    *(bytes<0>*)<sym> = t977;

    // 0x180ed3687: and r8d, eax
    *(bytes<0>*)<sym> = t978;

    // 0x180ed368a: add r8d, r8d
    *(bytes<0>*)<sym> = t979;

    // 0x180ed3690: sub r13d, r8d
    *(bytes<0>*)<sym> = t980;

    // 0x180ed3693: lea r14d, [r9 + r13]
    *(bytes<0>*)<sym> = t981;

    // 0x180ed36a0: and r8d, 0x1e
    *(bytes<0>*)<sym> = t982;

    // 0x180ed36a7: shl r9d, 9
    *(bytes<0>*)<sym> = t983;

    // 0x180ed36ae: and eax, r14d
    *(bytes<0>*)<sym> = t984;

    // 0x180ed36b1: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t985;
    *(uint8_t*)0x7fff001fee1e = t986;
    *(uint8_t*)0x7fff001fee1d = t987;
    *(uint8_t*)0x7fff001fee1c = t988;
    *(uint8_t*)0x7fff001fee1b = t989;
    *(uint8_t*)0x7fff001fee1a = t990;
    *(uint8_t*)0x7fff001fee19 = t991;
    *(uint64_t*)0x7fff001fee18 = v14996;

    // 0x180ed36b8: shr r14d, 1
    *(bytes<0>*)<sym> = t992;

    // 0x180ed36bb: and r14d, 0x1f0
    *(bytes<0>*)<sym> = t993;

    // 0x180ed36c2: shr r8d, 1
    *(bytes<0>*)<sym> = t994;

    // 0x180ed36c5: or r8d, r14d
    *(bytes<0>*)<sym> = t995;

    // 0x180ed36cd: and r12d, eax
    *(bytes<0>*)<sym> = t996;

    // 0x180ed36d0: and edi, eax
    *(bytes<0>*)<sym> = t997;

    // 0x180ed36d2: and edx, eax
    *(bytes<0>*)<sym> = t998;

    // 0x180ed36d4: mov dword ptr [rbp - 0x10], edx
    *(uint8_t*)0x7fff001fee23 = t999;
    *(uint8_t*)0x7fff001fee22 = t1000;
    *(uint8_t*)0x7fff001fee21 = t1001;
    *(uint32_t*)0x7fff001fee20 = v15066;

    // 0x180ed36da: shr r14d, 0xa
    *(bytes<0>*)<sym> = t1002;

    // 0x180ed36de: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t1003;
    *(uint8_t*)0x7fff001fee0e = t1004;
    *(uint8_t*)0x7fff001fee0d = t1005;
    *(uint8_t*)0x7fff001fee0c = t1006;
    *(uint8_t*)0x7fff001fee0b = t1007;
    *(uint8_t*)0x7fff001fee0a = t1008;
    *(uint8_t*)0x7fff001fee09 = t1009;
    *(uint64_t*)0x7fff001fee08 = v15084;

    // 0x180ed36e2: add esi, r10d
    *(bytes<0>*)<sym> = t1010;

    // 0x180ed36e5: and esi, eax
    *(bytes<0>*)<sym> = t1011;

    // 0x180ed36ee: cmp di, si
    *(bytes<0>*)<sym> = t1012;

    // 0x180ed36f4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v15136;

    // 0x180ed36f8: lea r14d, [rax + rbx]
    *(bytes<0>*)<sym> = t1013;

    // 0x180ed36ff: and eax, edx
    *(bytes<0>*)<sym> = t1014;

    // 0x180ed3701: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = t1015;
    *(uint8_t*)0x7fff001fedf2 = t1016;
    *(uint8_t*)0x7fff001fedf1 = t1017;
    *(uint32_t*)0x7fff001fedf0 = v15154;

    // 0x180ed3707: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t1018;
    *(uint8_t*)0x7fff001fedb6 = t1019;
    *(uint8_t*)0x7fff001fedb5 = t1020;
    *(uint8_t*)0x7fff001fedb4 = t1021;
    *(uint8_t*)0x7fff001fedb3 = t1022;
    *(uint8_t*)0x7fff001fedb2 = t1023;
    *(uint8_t*)0x7fff001fedb1 = t1024;
    *(uint64_t*)0x7fff001fedb0 = v15051;

    // 0x180ed370b: shr r12d, 7
    *(bytes<0>*)<sym> = t1025;

    // 0x180ed371a: cmp edi, edx
    *(bytes<0>*)<sym> = t1026;

    // 0x180ed3721: test ebx, 0x7ff
    *(bytes<0>*)<sym> = t1027;

    // 0x180ed372b: and edi, ecx
    *(bytes<0>*)<sym> = t1028;

    // 0x180ed372d: or edi, eax
    *(bytes<0>*)<sym> = t1029;

    // 0x180ed372f: add edi, r11d
    *(bytes<0>*)<sym> = t1030;

    // 0x180ed3737: lea r10d, [rdi + rax]
    *(bytes<0>*)<sym> = t1031;

    // 0x180ed373e: shl ecx, 4
    *(bytes<0>*)<sym> = t1032;

    // 0x180ed3741: or ecx, r12d
    *(bytes<0>*)<sym> = t1033;

    // 0x180ed3746: add ecx, r14d
    *(bytes<0>*)<sym> = t1034;

    // 0x180ed3749: shr r15d, 0xa
    *(bytes<0>*)<sym> = t1035;

    // 0x180ed374d: lea eax, [r15 + rbx*2]
    *(bytes<0>*)<sym> = t1036;

    // 0x180ed3751: add eax, 0x404
    *(bytes<0>*)<sym> = t1037;

    // 0x180ed375d: shr r11d, 6
    *(bytes<0>*)<sym> = t1038;

    // 0x180ed3764: shl r10d, 5
    *(bytes<0>*)<sym> = t1039;

    // 0x180ed3768: or r10d, r11d
    *(bytes<0>*)<sym> = t1040;

    // 0x180ed376b: and r10d, eax
    *(bytes<0>*)<sym> = t1041;

    // 0x180ed3773: and r12d, eax
    *(bytes<0>*)<sym> = t1042;

    // 0x180ed377b: and edx, eax
    *(bytes<0>*)<sym> = t1043;

    // 0x180ed377d: mov dword ptr [rbp - 0x120], edx
    *(uint8_t*)0x7fff001fed13 = t1044;
    *(uint8_t*)0x7fff001fed12 = t1045;
    *(uint8_t*)0x7fff001fed11 = t1046;
    *(uint32_t*)0x7fff001fed10 = v15361;

    // 0x180ed3788: cmp bx, si
    *(bytes<0>*)<sym> = t1047;

    // 0x180ed378e: mov esi, eax
    *(bytes<0>*)<sym> = t1048;

    // 0x180ed3790: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = t1048;

    // 0x180ed37a8: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x1b516977;

    // 0x180ed37b2: shl r14d, 9
    *(bytes<0>*)<sym> = t1049;

    // 0x180ed37b9: or r11d, r8d
    *(bytes<0>*)<sym> = t1050;

    // 0x180ed37bc: shl r8d, 0xa
    *(bytes<0>*)<sym> = t1051;

    // 0x180ed37c5: and r9d, eax
    *(bytes<0>*)<sym> = t1052;

    // 0x180ed37c8: or r9d, r8d
    *(bytes<0>*)<sym> = t1053;

    // 0x180ed37cf: lea r8d, [r13 + rax*2]
    *(bytes<0>*)<sym> = t1054;

    // 0x180ed37d4: add r8d, r9d
    *(bytes<0>*)<sym> = t1055;

    // 0x180ed37d7: lea edx, [r9 + r13]
    *(bytes<0>*)<sym> = t1056;

    // 0x180ed37db: add edx, 0x279
    *(bytes<0>*)<sym> = t1057;

    // 0x180ed37e1: add r10d, esi
    *(bytes<0>*)<sym> = t1058;

    // 0x180ed37e6: sub esi, r10d
    *(bytes<0>*)<sym> = t1059;

    // 0x180ed37e9: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t1060;
    *(uint8_t*)0x7fff001fedfe = t1061;
    *(uint8_t*)0x7fff001fedfd = t1062;
    *(uint8_t*)0x7fff001fedfc = t1063;
    *(uint8_t*)0x7fff001fedfb = t1064;
    *(uint8_t*)0x7fff001fedfa = t1065;
    *(uint8_t*)0x7fff001fedf9 = t1066;
    *(uint64_t*)0x7fff001fedf8 = v15504;

    // 0x180ed37f2: lea r13d, [rsi + rax]
    *(bytes<0>*)<sym> = t1067;

    // 0x180ed37fe: and r9d, eax
    *(bytes<0>*)<sym> = t1068;

    // 0x180ed3801: and edx, eax
    *(bytes<0>*)<sym> = t1069;

    // 0x180ed380a: cmp bx, dx
    *(bytes<0>*)<sym> = t1070;

    // 0x180ed3818: add eax, r8d
    *(bytes<0>*)<sym> = t1071;

    // 0x180ed381b: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t1072;
    *(uint8_t*)0x7fff001fee2a = t1073;
    *(uint8_t*)0x7fff001fee29 = t1074;
    *(uint32_t*)0x7fff001fee28 = v15571;

    // 0x180ed381e: and eax, esi
    *(bytes<0>*)<sym> = t1075;

    // 0x180ed3820: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t1076;
    *(uint8_t*)0x7fff001fee22 = t1077;
    *(uint8_t*)0x7fff001fee21 = t1078;
    *(uint32_t*)0x7fff001fee20 = v15587;

    // 0x180ed3825: cmp ax, dx
    *(bytes<0>*)<sym> = t1079;

    // 0x180ed382c: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = t1080;

    // 0x180ed3832: mov dword ptr [rbp - 0x118], r11d
    *(uint8_t*)0x7fff001fed1b = t1081;
    *(uint8_t*)0x7fff001fed1a = t1082;
    *(uint8_t*)0x7fff001fed19 = t1083;
    *(uint32_t*)0x7fff001fed18 = v15432;

    // 0x180ed3839: shr r11d, 1
    *(bytes<0>*)<sym> = t1084;

    // 0x180ed3844: and esi, edx
    *(bytes<0>*)<sym> = t1085;

    // 0x180ed3846: cmp ax, r14w
    *(bytes<0>*)<sym> = t1086;

    // 0x180ed3851: shr eax, 0xa
    *(bytes<0>*)<sym> = t1087;

    // 0x180ed3854: lea r14d, [rax + rdi*2]
    *(bytes<0>*)<sym> = t1088;

    // 0x180ed3858: add r14d, 0x234
    *(bytes<0>*)<sym> = t1089;

    // 0x180ed3862: shr r12d, 6
    *(bytes<0>*)<sym> = t1090;

    // 0x180ed3866: and r12d, r14d
    *(bytes<0>*)<sym> = t1091;

    // 0x180ed3869: shr r15d, 7
    *(bytes<0>*)<sym> = t1092;

    // 0x180ed3870: cmp dword ptr [rbp - 0x40], 0x5fe
    *(bytes<0>*)<sym> = t1093;

    // 0x180ed387b: and r14d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t1094;

    // 0x180ed3884: add ecx, eax
    *(bytes<0>*)<sym> = t1095;

    // 0x180ed388b: and ecx, eax
    *(bytes<0>*)<sym> = t1096;

    // 0x180ed388f: cmp word ptr [rbp - 0x120], cx
    *(bytes<0>*)<sym> = t1097;

    // 0x180ed3899: or eax, r14d
    *(bytes<0>*)<sym> = t1098;

    // 0x180ed389f: test r10d, 0x7ff
    *(bytes<0>*)<sym> = t1099;

    // 0x180ed38aa: and r14d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t1100;

    // 0x180ed38b1: cmp r9w, cx
    *(bytes<0>*)<sym> = t1101;

    // 0x180ed38b9: or r10d, r14d
    *(bytes<0>*)<sym> = t1102;

    // 0x180ed38bc: add r10d, r12d
    *(bytes<0>*)<sym> = t1103;

    // 0x180ed38bf: add r15d, edi
    *(bytes<0>*)<sym> = t1104;

    // 0x180ed38c2: add r15d, eax
    *(bytes<0>*)<sym> = t1105;

    // 0x180ed38c5: sub r15d, r10d
    *(bytes<0>*)<sym> = t1106;

    // 0x180ed38ce: and r12d, r13d
    *(bytes<0>*)<sym> = t1107;

    // 0x180ed38d1: and r13d, 0x600
    *(bytes<0>*)<sym> = t1108;

    // 0x180ed38d8: add r13d, esi
    *(bytes<0>*)<sym> = t1109;

    // 0x180ed38de: shl eax, 9
    *(bytes<0>*)<sym> = t1110;

    // 0x180ed38e1: or eax, r11d
    *(bytes<0>*)<sym> = t1111;

    // 0x180ed38e7: shl r13d, 0xa
    *(bytes<0>*)<sym> = t1112;

    // 0x180ed38eb: add r13d, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t1113;

    // 0x180ed38fa: lea ecx, [rcx + rsi*2]
    *(bytes<0>*)<sym> = t1114;

    // 0x180ed38fd: add ecx, 0x404
    *(bytes<0>*)<sym> = t1115;

    // 0x180ed3903: and r13d, ecx
    *(bytes<0>*)<sym> = t1116;

    // 0x180ed3909: add ebx, esi
    *(bytes<0>*)<sym> = t1117;

    // 0x180ed3910: add ebx, ecx
    *(bytes<0>*)<sym> = t1118;

    // 0x180ed3917: and r11d, ecx
    *(bytes<0>*)<sym> = t1119;

    // 0x180ed391a: add r13d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t1120;

    // 0x180ed391e: add ebx, eax
    *(bytes<0>*)<sym> = t1121;

    // 0x180ed3922: sub esi, r13d
    *(bytes<0>*)<sym> = t1122;

    // 0x180ed3925: neg r13d
    *(bytes<0>*)<sym> = t1123;

    // 0x180ed3930: and edi, r14d
    *(bytes<0>*)<sym> = t1124;

    // 0x180ed3933: mov dword ptr [rbp - 0x28], edi
    *(uint8_t*)0x7fff001fee0b = t1125;
    *(uint8_t*)0x7fff001fee0a = t1126;
    *(uint8_t*)0x7fff001fee09 = t1127;
    *(uint32_t*)0x7fff001fee08 = v16037;

    // 0x180ed3936: shr edi, 2
    *(bytes<0>*)<sym> = t1128;

    // 0x180ed3939: and ebx, r14d
    *(bytes<0>*)<sym> = t1129;

    // 0x180ed393f: cmp r9w, bx
    *(bytes<0>*)<sym> = t1130;

    // 0x180ed3947: add eax, r10d
    *(bytes<0>*)<sym> = t1131;

    // 0x180ed3950: test eax, 0x7ff
    *(bytes<0>*)<sym> = t1132;

    // 0x180ed3959: and r10d, ecx
    *(bytes<0>*)<sym> = t1133;

    // 0x180ed395c: or r10d, r14d
    *(bytes<0>*)<sym> = t1134;

    // 0x180ed3962: shr eax, 2
    *(bytes<0>*)<sym> = t1135;

    // 0x180ed3965: shr r9d, 0xa
    *(bytes<0>*)<sym> = t1136;

    // 0x180ed3969: lea r9d, [r9 + r15*2]
    *(bytes<0>*)<sym> = t1137;

    // 0x180ed396d: add r9d, 0x234
    *(bytes<0>*)<sym> = t1138;

    // 0x180ed3974: and edx, r9d
    *(bytes<0>*)<sym> = t1139;

    // 0x180ed3977: cmp r11w, r12w
    *(bytes<0>*)<sym> = t1140;

    // 0x180ed397f: shr r11d, 1
    *(bytes<0>*)<sym> = t1141;

    // 0x180ed3982: mov r14d, edx
    *(bytes<0>*)<sym> = t1142;

    // 0x180ed3985: shl edx, 9
    *(bytes<0>*)<sym> = t1143;

    // 0x180ed3988: or edx, r11d
    *(bytes<0>*)<sym> = t1144;

    // 0x180ed398b: and edx, r9d
    *(bytes<0>*)<sym> = t1145;

    // 0x180ed398e: shl r14d, 8
    *(bytes<0>*)<sym> = t1146;

    // 0x180ed3998: cmp cx, bx
    *(bytes<0>*)<sym> = t1147;

    // 0x180ed39b1: mov dword ptr [rbx + r11], r12d
    *(uint8_t*)0x7fff001fed7b = 0x1b;
    *(uint8_t*)0x7fff001fed7a = 0x51;
    *(uint8_t*)0x7fff001fed79 = 0x69;
    *(uint32_t*)0x7fff001fed78 = 0x1b516977;

    // 0x180ed39b7: test r13d, 0x7ff
    *(bytes<0>*)<sym> = t1148;

    // 0x180ed39c1: and ebx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t1149;

    // 0x180ed39c4: or ebx, r9d
    *(bytes<0>*)<sym> = t1150;

    // 0x180ed39c7: add ebx, edx
    *(bytes<0>*)<sym> = t1151;

    // 0x180ed39c9: add eax, r15d
    *(bytes<0>*)<sym> = t1152;

    // 0x180ed39cc: add eax, r14d
    *(bytes<0>*)<sym> = t1153;

    // 0x180ed39cf: add eax, r10d
    *(bytes<0>*)<sym> = t1154;

    // 0x180ed39d2: sub eax, ebx
    *(bytes<0>*)<sym> = t1155;

    // 0x180ed39d9: add edx, eax
    *(bytes<0>*)<sym> = t1156;

    // 0x180ed39e1: and r9d, edx
    *(bytes<0>*)<sym> = t1157;

    // 0x180ed39e4: shl edx, 9
    *(bytes<0>*)<sym> = t1158;

    // 0x180ed39e7: add r8d, edi
    *(bytes<0>*)<sym> = t1159;

    // 0x180ed39ea: or edi, edx
    *(bytes<0>*)<sym> = t1160;

    // 0x180ed39ef: and edi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t1161;

    // 0x180ed39f7: add r8d, edx
    *(bytes<0>*)<sym> = t1162;

    // 0x180ed39fa: add r8d, r10d
    *(bytes<0>*)<sym> = t1163;

    // 0x180ed39fd: add edi, edi
    *(bytes<0>*)<sym> = t1164;

    // 0x180ed3a02: sub r8d, edi
    *(bytes<0>*)<sym> = t1165;

    // 0x180ed3a0c: shr edi, 0xa
    *(bytes<0>*)<sym> = t1166;

    // 0x180ed3a0f: lea ebx, [rdi + rsi*2]
    *(bytes<0>*)<sym> = t1167;

    // 0x180ed3a15: shr r9d, 1
    *(bytes<0>*)<sym> = t1168;

    // 0x180ed3a18: and r9d, ebx
    *(bytes<0>*)<sym> = t1169;

    // 0x180ed3a23: and edx, ebx
    *(bytes<0>*)<sym> = t1170;

    // 0x180ed3a25: and r8d, ebx
    *(bytes<0>*)<sym> = t1171;

    // 0x180ed3a2e: shr edi, 2
    *(bytes<0>*)<sym> = t1172;

    // 0x180ed3a34: cmp r10w, dx
    *(bytes<0>*)<sym> = t1173;

    // 0x180ed3a3e: cmp r8w, dx
    *(bytes<0>*)<sym> = t1174;

    // 0x180ed3a5e: mov dword ptr [r10 + rdx], r11d
    *(uint8_t*)0x7fff001ff03b = t749;
    *(uint8_t*)0x7fff001ff03a = t750;
    *(uint8_t*)0x7fff001ff039 = t751;
    *(uint8_t*)0x7fff001ff038 = t752;
    *(uint32_t*)0x7fff001ff038 = v8099;

    // 0x180ed3a65: add r10d, esi
    *(bytes<0>*)<sym> = t1175;

    // 0x180ed3a68: add r10d, r9d
    *(bytes<0>*)<sym> = t1176;

    // 0x180ed3a6e: sub edx, r15d
    *(bytes<0>*)<sym> = t1177;

    // 0x180ed3a71: sub edx, ebx
    *(bytes<0>*)<sym> = t1178;

    // 0x180ed3a75: and esi, r12d
    *(bytes<0>*)<sym> = t1179;

    // 0x180ed3a78: shl edx, 0xb
    *(bytes<0>*)<sym> = t1180;

    // 0x180ed3a7b: or r8d, edx
    *(bytes<0>*)<sym> = t1181;

    // 0x180ed3a7e: and r10d, r12d
    *(bytes<0>*)<sym> = t1182;

    // 0x180ed3a84: cmp cx, r10w
    *(bytes<0>*)<sym> = t1183;

    // 0x180ed3a8e: mov r14d, r9d
    *(bytes<0>*)<sym> = t1184;

    // 0x180ed3a98: and ecx, r9d
    *(bytes<0>*)<sym> = t1185;

    // 0x180ed3a9b: or ecx, r11d
    *(bytes<0>*)<sym> = t1186;

    // 0x180ed3aa0: mov r9d, ebx
    *(bytes<0>*)<sym> = t1187;

    // 0x180ed3aab: and edi, ebx
    *(bytes<0>*)<sym> = t1188;

    // 0x180ed3aaf: cmp si, r10w
    *(bytes<0>*)<sym> = t1189;

    // 0x180ed3ad6: mov qword ptr [r10 + rsi], r9
    *(uint8_t*)0x7fff001ff037 = t1190;
    *(uint8_t*)0x7fff001ff036 = t1191;
    *(uint8_t*)0x7fff001ff035 = t1192;
    *(uint8_t*)0x7fff001ff034 = t1193;
    *(uint8_t*)0x7fff001ff033 = t1194;
    *(uint8_t*)0x7fff001ff032 = t1195;
    *(uint8_t*)0x7fff001ff031 = t1196;
    *(uint64_t*)0x7fff001ff030 = v16720;

    // 0x180ed3ada: or ebx, edi
    *(bytes<0>*)<sym> = t1197;

    // 0x180ed3adc: add eax, ecx
    *(bytes<0>*)<sym> = t1198;

    // 0x180ed3ade: add eax, 0x11a
    *(bytes<0>*)<sym> = t1199;

    // 0x180ed3ae3: sub eax, ebx
    *(bytes<0>*)<sym> = t1200;

    // 0x180ed3aea: and edx, ecx
    *(bytes<0>*)<sym> = t1201;

    // 0x180ed3aec: shl eax, 0x16
    *(bytes<0>*)<sym> = t1202;

    // 0x180ed3aef: or edx, eax
    *(bytes<0>*)<sym> = t1203;

    // 0x180ed3af6: and r8d, eax
    *(bytes<0>*)<sym> = t1204;

    // 0x180ed3af9: shr edx, 0x14
    *(bytes<0>*)<sym> = t1205;

    // 0x180ed3b19: lea r10d, [rcx + rax]
    *(bytes<0>*)<sym> = t1206;

    // 0x180ed3b24: lea esi, [r10 + 2]
    *(bytes<0>*)<sym> = t1207;

    // 0x180ed3b30: and edx, r12d
    *(bytes<0>*)<sym> = t1208;

    // 0x180ed3b43: cmp bl, dil
    *(bytes<0>*)<sym> = t1209;

    // 0x180ed3b4c: cmp bl, sil
    *(bytes<0>*)<sym> = t1210;

    // 0x180ed3bdc: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v17063;

    // 0x180ed3be5: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v17082;

    // 0x180ed3be9: lea r8d, [rcx + 0x57a]
    *(bytes<0>*)<sym> = t1211;

    // 0x180ed3bf3: and r9d, r12d
    *(bytes<0>*)<sym> = t1212;

    // 0x180ed3bf6: and r10d, 2
    *(bytes<0>*)<sym> = t1213;

    // 0x180ed3bfa: add r10d, r10d
    *(bytes<0>*)<sym> = t1214;

    // 0x180ed3bfd: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t1215;
    *(uint8_t*)0x7fff001fedf6 = t1216;
    *(uint8_t*)0x7fff001fedf5 = t1217;
    *(uint8_t*)0x7fff001fedf4 = t1218;
    *(uint8_t*)0x7fff001fedf3 = t1219;
    *(uint8_t*)0x7fff001fedf2 = t1220;
    *(uint8_t*)0x7fff001fedf1 = t1221;
    *(uint64_t*)0x7fff001fedf0 = v17119;

    // 0x180ed3c01: sub r8d, r10d
    *(bytes<0>*)<sym> = t1222;

    // 0x180ed3c04: and r8d, r12d
    *(bytes<0>*)<sym> = t1223;

    // 0x180ed3c07: mov edi, ecx
    *(bytes<0>*)<sym> = t1224;

    // 0x180ed3c09: shr edi, 0xb
    *(bytes<0>*)<sym> = t1225;

    // 0x180ed3c0e: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = t1226;
    *(uint8_t*)0x7fff001fedfa = t1227;
    *(uint8_t*)0x7fff001fedf9 = t1228;
    *(uint32_t*)0x7fff001fedf8 = v16869;

    // 0x180ed3c17: cmp edx, r10d
    *(bytes<0>*)<sym> = t1229;

    // 0x180ed3c1e: add edi, esi
    *(bytes<0>*)<sym> = t1230;

    // 0x180ed3c20: cmp r9w, dx
    *(bytes<0>*)<sym> = t1231;

    // 0x180ed3c2b: mov edx, ebx
    *(bytes<0>*)<sym> = t1232;

    // 0x180ed3c2d: and edx, r12d
    *(bytes<0>*)<sym> = t1233;

    // 0x180ed3c30: cmp r9w, r8w
    *(bytes<0>*)<sym> = t1234;

    // 0x180ed3c38: mov r9d, ebx
    *(bytes<0>*)<sym> = t1235;

    // 0x180ed3c3b: shl ebx, 0xb
    *(bytes<0>*)<sym> = t1236;

    // 0x180ed3c3e: or ebx, r8d
    *(bytes<0>*)<sym> = t1237;

    // 0x180ed3c41: and r9d, r12d
    *(bytes<0>*)<sym> = t1238;

    // 0x180ed3c4e: lea r10d, [rdi + r8]
    *(bytes<0>*)<sym> = t1239;

    // 0x180ed3c52: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t1240;
    *(uint8_t*)0x7fff001fed1e = t1241;
    *(uint8_t*)0x7fff001fed1d = t1242;
    *(uint8_t*)0x7fff001fed1c = t1243;
    *(uint8_t*)0x7fff001fed1b = t1244;
    *(uint8_t*)0x7fff001fed1a = t1245;
    *(uint8_t*)0x7fff001fed19 = t1246;
    *(uint64_t*)0x7fff001fed18 = v17283;

    // 0x180ed3c59: and r12d, r10d
    *(bytes<0>*)<sym> = t1247;

    // 0x180ed3c5f: cmp r12d, r8d
    *(bytes<0>*)<sym> = t1248;

    // 0x180ed3c66: test edi, 0x7ff
    *(bytes<0>*)<sym> = t1249;

    // 0x180ed3c75: and edi, esi
    *(bytes<0>*)<sym> = t1250;

    // 0x180ed3c77: or edi, r10d
    *(bytes<0>*)<sym> = t1251;

    // 0x180ed3c7a: add edi, ecx
    *(bytes<0>*)<sym> = t1252;

    // 0x180ed3c7c: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t1253;
    *(uint8_t*)0x7fff001fed26 = t1254;
    *(uint8_t*)0x7fff001fed25 = t1255;
    *(uint8_t*)0x7fff001fed24 = t1256;
    *(uint8_t*)0x7fff001fed23 = t1257;
    *(uint8_t*)0x7fff001fed22 = t1258;
    *(uint8_t*)0x7fff001fed21 = t1259;
    *(uint64_t*)0x7fff001fed20 = v17349;

    // 0x180ed3c83: cmp dx, r12w
    *(bytes<0>*)<sym> = t1260;

    // 0x180ed3c8e: cmp dx, r9w
    *(bytes<0>*)<sym> = t1261;

    // 0x180ed3ca0: mov byte ptr [rdx + rsi], al
    *(uint8_t*)0x7fff001fed78 = t1262;
    *(uint8_t*)0x7fff001fed78 = t1262;

    // 0x180ed3ca7: shl ecx, 0x16
    *(bytes<0>*)<sym> = t1263;

    // 0x180ed3caf: and ebx, eax
    *(bytes<0>*)<sym> = t1264;

    // 0x180ed3cb8: sub ebx, r10d
    *(bytes<0>*)<sym> = t1265;

    // 0x180ed3cbb: add ebx, ecx
    *(bytes<0>*)<sym> = t1266;

    // 0x180ed3d0f: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v17528;

    // 0x180ed3e23: add ebx, r10d
    *(bytes<0>*)<sym> = t1267;

    // 0x180ed3e2a: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v17839;

    // 0x180ed3e3e: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v17858;

    // 0x180ed3e60: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v17903;

    // 0x180ed3eb3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4ee54ddd2c25ef9a;

    // 0x180ed3ee5: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v18057;

    // 0x180ed3f6b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v18231;

    // 0x180ed3f8d: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v18259;

    // 0x180ed3fa1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v18295;

    // 0x180ed3fb9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xee;
    *(uint8_t*)0x7fff001fed96 = 0x7b;
    *(uint8_t*)0x7fff001fed95 = 0x31;
    *(uint8_t*)0x7fff001fed94 = 0xf9;
    *(uint8_t*)0x7fff001fed93 = 0xa9;
    *(uint8_t*)0x7fff001fed92 = 0xa5;
    *(uint8_t*)0x7fff001fed91 = 0xf8;
    *(uint64_t*)0x7fff001fed90 = v18321;

    // 0x180ed400a: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0xd5;
    *(uint8_t*)0x7fff001fed9d = 0x89;
    *(uint8_t*)0x7fff001fed9c = 0x8b;
    *(uint8_t*)0x7fff001fed9b = 0x7f;
    *(uint8_t*)0x7fff001fed9a = 0xae;
    *(uint8_t*)0x7fff001fed99 = 0xfb;
    *(uint64_t*)0x7fff001fed98 = v18412;

    // 0x180ed4015: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v18430;

    // 0x180ed4060: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x12;
    *(uint8_t*)0x7fff001fedbe = 0xda;
    *(uint8_t*)0x7fff001fedbd = 0x31;
    *(uint8_t*)0x7fff001fedbc = 0x53;
    *(uint8_t*)0x7fff001fedbb = 0xcd;
    *(uint8_t*)0x7fff001fedba = 0xef;
    *(uint8_t*)0x7fff001fedb9 = 0x2d;
    *(uint64_t*)0x7fff001fedb8 = v18526;

    // 0x180ed406a: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x180ed409c: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x8e;
    *(uint8_t*)0x7fff001fed16 = 0x49;
    *(uint8_t*)0x7fff001fed15 = 0xba;
    *(uint8_t*)0x7fff001fed14 = 0x72;
    *(uint8_t*)0x7fff001fed13 = 0x49;
    *(uint8_t*)0x7fff001fed12 = 0xe3;
    *(uint8_t*)0x7fff001fed11 = 0x44;
    *(uint64_t*)0x7fff001fed10 = v18606;

    // 0x180ed40ee: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v18704;

    // 0x180ed40fa: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v18726;

    // 0x180ed41a5: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v18917;

    // 0x180ed41f1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x692bddb23d5a5770;

    // 0x180ed4228: mov dword ptr [r10 + rcx], ebx
    *(uint8_t*)0x7fff001ff023 = t1268;
    *(uint8_t*)0x7fff001ff022 = t1269;
    *(uint8_t*)0x7fff001ff021 = t1270;
    *(uint8_t*)0x7fff001ff020 = t1271;
    *(uint32_t*)0x7fff001ff020 = v17830;

    // 0x180ed4243: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x3;

    // 0x180ed4253: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x28;
    *(uint8_t*)0x7fff001fedd6 = 0x45;
    *(uint8_t*)0x7fff001fedd5 = 0x68;
    *(uint8_t*)0x7fff001fedd4 = 0x6a;
    *(uint8_t*)0x7fff001fedd3 = 0xce;
    *(uint8_t*)0x7fff001fedd2 = 0x89;
    *(uint8_t*)0x7fff001fedd1 = 0x20;
    *(uint64_t*)0x7fff001fedd0 = v19118;

    // 0x180ed427c: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v19190;

    // 0x180ed42a2: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x19;
    *(uint8_t*)0x7fff001fed2e = 0x9;
    *(uint8_t*)0x7fff001fed2d = 0x44;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x58;
    *(uint8_t*)0x7fff001fed2a = 0xeb;
    *(uint8_t*)0x7fff001fed29 = 0x75;
    *(uint64_t*)0x7fff001fed28 = v19246;

    // 0x180ed4345: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v19372;

    // 0x180ed43d0: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t1272;
    *(uint8_t*)0x7fff001fedde = t1273;
    *(uint8_t*)0x7fff001feddd = t1274;
    *(uint8_t*)0x7fff001feddc = t1275;
    *(uint8_t*)0x7fff001feddb = t1276;
    *(uint8_t*)0x7fff001fedda = t1277;
    *(uint8_t*)0x7fff001fedd9 = t1278;
    *(uint64_t*)0x7fff001fedd8 = v19600;

    // 0x180ed4448: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t1279;
    *(uint8_t*)0x7fff001fedce = t1280;
    *(uint8_t*)0x7fff001fedcd = t1281;
    *(uint8_t*)0x7fff001fedcc = t1282;
    *(uint8_t*)0x7fff001fedcb = t1283;
    *(uint8_t*)0x7fff001fedca = t1284;
    *(uint8_t*)0x7fff001fedc9 = t1285;
    *(uint64_t*)0x7fff001fedc8 = v19786;

    // 0x180ed44b9: shl esi, 0xb
    *(bytes<0>*)<sym> = t1286;

    // 0x180ed44bc: add esi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t1287;

    // 0x180ed44c4: and esi, eax
    *(bytes<0>*)<sym> = t1288;

    // 0x180ed44cd: shl eax, 0x16
    *(bytes<0>*)<sym> = t1289;

    // 0x180ed44d0: add esi, eax
    *(bytes<0>*)<sym> = t1290;

    // 0x180ed44d2: add esi, 0x85000000
    *(bytes<0>*)<sym> = t1291;

    // 0x180ed44e5: cmp rsi, 2
    *(bytes<0>*)<sym> = t1292;

    // 0x180ed44ed: cmp rsi, rax
    *(bytes<0>*)<sym> = t1293;

    // 0x180ed44f0: sbb edi, 0
    *(bytes<0>*)<sym> = t1294;

    // 0x180ed4508: mov dword ptr [r9 + rsi], r10d
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x3;
    *(uint32_t*)0x7fff001ff028 = 0x3;

    // 0x180ed45a6: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v20220;

    // 0x180ed4614: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v20331;

    // 0x180ed461b: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v20355;

    // 0x180ed4667: mov qword ptr [rbp - 0x1e0], rbx
    *(uint8_t*)0x7fff001fec57 = t1295;
    *(uint8_t*)0x7fff001fec56 = t1296;
    *(uint8_t*)0x7fff001fec55 = t1297;
    *(uint8_t*)0x7fff001fec54 = t1298;
    *(uint8_t*)0x7fff001fec53 = t1299;
    *(uint8_t*)0x7fff001fec52 = t1300;
    *(uint8_t*)0x7fff001fec51 = t1301;
    *(uint64_t*)0x7fff001fec50 = v20438;

    // 0x180ed46be: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xe7;
    *(uint8_t*)0x7fff001fedc6 = 0x62;
    *(uint8_t*)0x7fff001fedc5 = 0xd0;
    *(uint8_t*)0x7fff001fedc4 = 0x31;
    *(uint8_t*)0x7fff001fedc3 = 0x66;
    *(uint8_t*)0x7fff001fedc2 = 0x4f;
    *(uint8_t*)0x7fff001fedc1 = 0xe0;
    *(uint64_t*)0x7fff001fedc0 = v20545;

    // 0x180ed474c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v20689;

    // 0x180ed47d9: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x7842bf;

    // 0x180ed47e2: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x7842bf;

    // 0x180ed4809: cmp r14d, eax
    *(bytes<0>*)<sym> = 0xff6f7eee;

    // 0x180ed4830: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0xb87de9d;

    // 0x180ed4836: cmp r8d, 0x4782163
    *(bytes<0>*)<sym> = 0xfb87de9d;

    // 0x180ed4843: cmp r9d, 0x62d0316
    *(bytes<0>*)<sym> = 0xfb87de9d;

    // 0x180ed485d: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0xbf5fbd8;

    // 0x180ed4869: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xbf5fbd8;

    // 0x180ed487a: mov qword ptr [rsi], r11
    *(uint8_t*)0x7fff001fee47 = 0x19;
    *(uint8_t*)0x7fff001fee46 = 0x9;
    *(uint8_t*)0x7fff001fee45 = 0x44;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x58;
    *(uint8_t*)0x7fff001fee42 = 0xeb;
    *(uint8_t*)0x7fff001fee41 = 0x75;
    *(uint64_t*)0x7fff001fee40 = v21102;

    // 0x180ed4881: mov qword ptr [rsi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t1302;
    *(uint8_t*)0x7fff001fee7e = t1303;
    *(uint8_t*)0x7fff001fee7d = t1304;
    *(uint8_t*)0x7fff001fee7c = t1305;
    *(uint8_t*)0x7fff001fee7b = t1306;
    *(uint8_t*)0x7fff001fee7a = t1307;
    *(uint8_t*)0x7fff001fee79 = t1308;
    *(uint64_t*)0x7fff001fee78 = v21115;

    // 0x180ed4889: mov qword ptr [rsi + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t1309;
    *(uint8_t*)0x7fff001feebe = t1310;
    *(uint8_t*)0x7fff001feebd = t1311;
    *(uint8_t*)0x7fff001feebc = t1312;
    *(uint8_t*)0x7fff001feebb = t1313;
    *(uint8_t*)0x7fff001feeba = t1314;
    *(uint8_t*)0x7fff001feeb9 = t1315;
    *(uint64_t*)0x7fff001feeb8 = v21128;

    // 0x180ed488d: mov qword ptr [rsi + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t1316;
    *(uint8_t*)0x7fff001feec6 = t1317;
    *(uint8_t*)0x7fff001feec5 = t1318;
    *(uint8_t*)0x7fff001feec4 = t1319;
    *(uint8_t*)0x7fff001feec3 = t1320;
    *(uint8_t*)0x7fff001feec2 = t1321;
    *(uint8_t*)0x7fff001feec1 = t1322;
    *(uint64_t*)0x7fff001feec0 = v20131;

    // 0x180ed4898: mov qword ptr [rsi + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v21152;

    // 0x180ed48a6: mov qword ptr [rsi + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v21165;

    // 0x180ed48b4: mov qword ptr [rsi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1323;
    *(uint8_t*)0x7fff001fef36 = t1324;
    *(uint8_t*)0x7fff001fef35 = t1325;
    *(uint8_t*)0x7fff001fef34 = t1326;
    *(uint8_t*)0x7fff001fef33 = t1327;
    *(uint8_t*)0x7fff001fef32 = t1328;
    *(uint8_t*)0x7fff001fef31 = t1329;
    *(uint64_t*)0x7fff001fef30 = v21178;

    // 0x180ed48bb: mov qword ptr [rsi + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t1330;
    *(uint8_t*)0x7fff001fef66 = t1331;
    *(uint8_t*)0x7fff001fef65 = t1332;
    *(uint8_t*)0x7fff001fef64 = t1333;
    *(uint8_t*)0x7fff001fef63 = t1334;
    *(uint8_t*)0x7fff001fef62 = t1335;
    *(uint8_t*)0x7fff001fef61 = t1336;
    *(uint64_t*)0x7fff001fef60 = v20503;

    // 0x180ed48c6: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0xe7;
    *(uint8_t*)0x7fff001fefb6 = 0x62;
    *(uint8_t*)0x7fff001fefb5 = 0xd0;
    *(uint8_t*)0x7fff001fefb4 = 0x31;
    *(uint8_t*)0x7fff001fefb3 = 0x66;
    *(uint8_t*)0x7fff001fefb2 = 0x4f;
    *(uint8_t*)0x7fff001fefb1 = 0xe0;
    *(uint64_t*)0x7fff001fefb0 = v21202;

    // 0x180ed48cd: mov qword ptr [rsi + 0x188], r15
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v20715;

    // 0x180ed48de: mov qword ptr [rsi + 0x180], r8
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v21228;

    // 0x180ed491c: mov qword ptr [rsi + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x83;
    *(uint8_t*)0x7fff001fefd6 = 0xda;
    *(uint8_t*)0x7fff001fefd5 = 0xad;
    *(uint8_t*)0x7fff001fefd4 = 0xd8;
    *(uint8_t*)0x7fff001fefd3 = 0xb6;
    *(uint8_t*)0x7fff001fefd2 = 0x37;
    *(uint8_t*)0x7fff001fefd1 = 0xa2;
    *(uint64_t*)0x7fff001fefd0 = v21320;

    // 0x180ed498d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xfa;
    *(uint8_t*)0x7fff001fefde = 0x58;
    *(uint8_t*)0x7fff001fefdd = 0x1f;
    *(uint8_t*)0x7fff001fefdc = 0x90;
    *(uint8_t*)0x7fff001fefdb = 0x3d;
    *(uint8_t*)0x7fff001fefda = 0x79;
    *(uint8_t*)0x7fff001fefd9 = 0xae;
    *(uint64_t*)0x7fff001fefd8 = v21433;

    // 0x1803975dd: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x75;
    *(uint64_t*)0x7fff001fee38 = 0x1803975e2;

    // 0x1803975ea: call r10
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x75;
    *(uint64_t*)0x7fff001feff8 = 0x1803975ed;

    // 0x83daadd8b637a678: add byte ptr [rax], al
    *(uint8_t*)0xe762d031664fe089 = 0x32;
```
