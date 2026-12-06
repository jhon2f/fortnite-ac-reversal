# Devirtualized pseudocode — chain driver_1403edd20

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403edd20` |
| seed | `0x658353b506f6ca8c` |
| insns_emulated | `2253` |
| expected_insns | `1974` |
| halt_reason | `cpu_fault=2 (disasm='int3' va=0x1404035fb)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1404035fb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1946 |
| raw mem_writes | 2725 |
| stmts after lifting | 4671 |
| constant-only writes before fold | 2573 |
| constant-only writes after fold  | 2573 |
| byte-stores coalesced | 294 |
| stmts killed by DCE | 2035 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x140425edf
   rcx = 0x1404035f3
   rdx = 0x7fff001fefe8
   r12 = 0x7fff001fee08
   r13 = 0x0
   rsp = 0x7fff001fedf8
   rip = 0x1404035fb
```

## CSE common sub-expressions

```
    t1 = (v4241 * v3749)
    t2 = (v4249 ^ v4247)
    t3 = (v4251 * v4247)
    t4 = (v4262 >> 0x3c)
    t5 = (v4271 >> 0x20)
    t6 = (v4273 >> (zext<64>(extract<7:0>(v4264)) & 0x3f))
    t7 = (v4280 ^ v4258)
    t8 = (v4295 * v4247)
    t9 = (v4310 ^ v4308)
   t10 = (v4312 * v4308)
   t11 = (v4323 >> 0x3c)
   t12 = (v4332 >> 0x20)
   t13 = (v4334 >> (zext<64>(extract<7:0>(v4325)) & 0x3f))
   t14 = (v4341 ^ v4319)
   t15 = (v4357 ^ v4355)
   t16 = (v4359 * v4355)
   t17 = (v4370 >> 0x3c)
   t18 = (v4379 >> 0x20)
   t19 = (v4381 >> (zext<64>(extract<7:0>(v4372)) & 0x3f))
   t20 = (v4348 * v4308)
   t21 = (v4388 ^ v4366)
   t22 = (v4399 * v4355)
   t23 = (v4406 ^ v4395)
   t24 = (v4419 ^ v4417)
   t25 = (v4421 * v4417)
   t26 = (v4432 >> 0x3c)
   t27 = (v4441 >> 0x20)
   t28 = (v4443 >> (zext<64>(extract<7:0>(v4434)) & 0x3f))
   t29 = (v4457 ^ v4410)
   t30 = (v4450 ^ v4428)
   t31 = (v4466 * v4417)
   t32 = (v4473 ^ v4395)
   t33 = (v4484 ^ v4477)
   t34 = (v3829 + v4495)
   t35 = (v4306 ^ v4395)
   t36 = (v4551 + v4533)
   t37 = (v4486 | v4459)
   t38 = concat(0x0, ((v4573 == 1) ? 0x1 : 0x0))
   t39 = (v4243 ^ v4577)
   t40 = (v4579 * v4577)
   t41 = (v4590 >> 0x3c)
   t42 = (v4599 >> 0x20)
   t43 = (v4601 >> (zext<64>(extract<7:0>(v4592)) & 0x3f))
   t44 = (v4608 ^ v4586)
   t45 = (v4615 * v4577)
   t46 = (v4622 ^ v4395)
   t47 = concat(0x0, ((v4641 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4647)
   t49 = (v4553 * v4655)
   t50 = (v4687 - v4672)
   t51 = (v4710 + v4672)
   t52 = (v4872 - v4722)
   t53 = (v4922 + v4874)
   t54 = (v5513 - v4722)
   t55 = (v5531 + v5523)
   t56 = (v5601 - v5571)
   t57 = (v5724 - v4722)
   t58 = (v5742 - v5624)
   t59 = (v5760 + v5752)
   t60 = (v5826 - v5828)
   t61 = (v5828 + v5840)
   t62 = (v4865 - v5844)
   t63 = (v5865 + v5857)
   t64 = (v5886 - v5888)
   t65 = (v5890 - v5879)
   t66 = (v5972 * v4648)
   t67 = (v5974 + v5888)
   t68 = (v5888 - v5828)
   t69 = (v5986 - v5953)
   t70 = (v5994 + v5819)
   t71 = (v5819 - v4722)
   t72 = (v6037 - v5624)
   t73 = (v6076 + v6068)
   t74 = (v6086 + v3736)
   t75 = (v6088 + v5624)
   t76 = (v6104 + v6114)
   t77 = (v6128 * v6130)
   t78 = (v6132 - v6136)
   t79 = (v6130 - v6136)
   t80 = (v6136 + v6148)
   t81 = (v6152 - v6148)
   t82 = (v6138 - v6148)
   t83 = (v6326 + v6220)
   t84 = (v6338 + v6126)
   t85 = (v6340 + 0xded6b)
   t86 = (v6385 + v5898)
   t87 = (v6405 * v4648)
   t88 = (v6407 + v6338)
   t89 = (v6397 + v6455)
   t90 = (v6478 - v6242)
   t91 = (v6488 + v6480)
   t92 = (v6500 + v6508)
   t93 = (v6531 - v6251)
   t94 = (v6541 + v6533)
   t95 = (v6553 + v6561)
   t96 = (v6752 - v6754)
   t97 = (v6764 + v6756)
   t98 = (v6780 + v6774)
   t99 = (v6820 + v6687)
  t100 = (v6845 + v6847)
  t101 = (v6857 - v6849)
  t102 = (v6867 + v6859)
  t103 = (v6893 + v6885)
  t104 = (v6903 - v6849)
  t105 = (v6919 - v6915)
  t106 = (v6935 + v6927)
  t107 = (v6949 - v6915)
  t108 = (v6973 + v6965)
  t109 = (v6983 + v3736)
  t110 = (v7001 + v6915)
  t111 = (v7025 + v7017)
  t112 = (v7027 + v7035)
  t113 = (v6407 - v7058)
  t114 = (v7068 + v7060)
  t115 = (v7090 + v7082)
  t116 = (v7114 + v7104)
  t117 = (v7104 - v7124)
  t118 = (v7136 + v7128)
  t119 = (v7158 + v7150)
  t120 = (v5978 + v7058)
  t121 = (v7188 + v7124)
  t122 = (v7204 + v7168)
  t123 = (v7220 + v7212)
  t124 = (v7222 + v6342)
  t125 = (v7257 + v7255)
  t126 = (v7278 + v7255)
  t127 = (v7259 + v2390)
  t128 = (v7307 + v7299)
  t129 = (v7360 ^ v7358)
  t130 = concat(0x0, (((~(v7380) & ~(v7384)) == 1) ? 0x1 : 0x0))
  t131 = (v7388 ^ v7358)
  t132 = (v7390 - v7362)
  t133 = (v7405 + v7397)
  t134 = (v7407 * v7386)
  t135 = concat(0x0, (((~(v7430) & ~(v7434)) == 1) ? 0x1 : 0x0))
  t136 = (v7451 - v7362)
  t137 = (v7453 - v7415)
  t138 = (v7461 - v7341)
  t139 = (v7477 + v7469)
  t140 = (v7479 * v7438)
  t141 = (v7362 + v7341)
  t142 = (v7491 + v7415)
  t143 = (v7499 + v7487)
  t144 = (v7515 ^ v7358)
  t145 = (v7524 ^ v7358)
  t146 = (v7526 - v7517)
  t147 = (v7541 + v7533)
  t148 = (v7543 * v7386)
  t149 = (v7517 + v7343)
  t150 = (v7563 + v7555)
  t151 = (v7565 + v7551)
  t152 = concat(extract<63:8>(v7533), ((v7596 == 1) ? 0x1 : 0x0))
  t153 = concat(extract<63:8>(v7058), (((~(v7608) & ~(v7612)) == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v7915)
  t155 = concat(extract<63:8>(v7916), ~(extract<7:0>(v7614)))
  t156 = concat(extract<63:8>(v7533), (((v7596 == 1) ? 0x1 : 0x0) | ~(extract<7:0>(v7614))))
  t157 = zext<?>(v7952)
  t158 = zext<?>(v7955)
  t159 = (v7981 * v7963)
  t160 = (v8027 + v7983)
  t161 = (v8037 * v2057)
  t162 = (v8386 ^ v8384)
  t163 = (v8388 * v8384)
  t164 = (v8399 >> 0x3c)
  t165 = (v8408 >> 0x20)
  t166 = (v8410 >> (zext<64>(extract<7:0>(v8401)) & 0x3f))
  t167 = (v8417 ^ v8395)
  t168 = (v8442 * v8384)
  t169 = (v8455 ^ v8453)
  t170 = (v8457 * v8453)
  t171 = (v8468 >> 0x3c)
  t172 = (v8477 >> 0x20)
  t173 = (v8479 >> (zext<64>(extract<7:0>(v8470)) & 0x3f))
  t174 = (v8486 ^ v8464)
  t175 = (v8493 * v8453)
  t176 = (v8449 ^ v8500)
  t177 = (v8511 ^ v8504)
  t178 = (v8522 ^ v8520)
  t179 = (v8524 * v8520)
  t180 = (v8535 >> 0x3c)
  t181 = (v8544 >> 0x20)
  t182 = (v8546 >> (zext<64>(extract<7:0>(v8537)) & 0x3f))
  t183 = (v8553 ^ v8531)
  t184 = (v8560 * v8520)
  t185 = (v8567 ^ v8500)
  t186 = (v8580 ^ v8578)
  t187 = (v8593 * v8578)
  t188 = (v8604 >> 0x3c)
  t189 = (v8613 >> 0x20)
  t190 = (v8615 >> (zext<64>(extract<7:0>(v8606)) & 0x3f))
  t191 = (v8629 ^ v8571)
  t192 = (v8631 | v8513)
  t193 = (v8622 ^ v8600)
  t194 = (v8645 * v8578)
  t195 = (v8652 ^ v8500)
  t196 = (v8663 ^ v8656)
  t197 = zext<?>(v8678)
  t198 = zext<?>(v8681)
  t199 = (v8702 * v8682)
  t200 = (v8665 | v8638)
  t201 = concat(0x0, ((v8726 == 1) ? 0x1 : 0x0))
  t202 = (v8382 ^ v8730)
  t203 = (v8732 * v8730)
  t204 = (v8743 >> 0x3c)
  t205 = (v8752 >> 0x20)
  t206 = (v8754 >> (zext<64>(extract<7:0>(v8745)) & 0x3f))
  t207 = zext<?>(v8861)
  t208 = (v8761 ^ v8739)
  t209 = (v8869 * v8730)
  t210 = (v8876 ^ v8500)
  t211 = (v8880 - v8887)
  t212 = (v8903 + v8895)
  t213 = (v8905 * v8862)
  t214 = (v8913 + v8887)
  t215 = zext<?>(v9116)
  t216 = concat(extract<63:8>(v9117), (extract<7:0>(v9114) & (((~(v7430) & ~(v7434)) == 1) ? 0x1 : 0x0)))
  t217 = (v9128 - v8919)
  t218 = zext<?>(v9139)
  t219 = (v9130 * v9140)
  t220 = concat(extract<63:8>(v9140), 0x0)
  t221 = (v9330 * v9332)
  t222 = (v9338 + v9334)
  t223 = (v9323 - v8919)
  t224 = (v9363 - v9153)
  t225 = (v9417 + v9371)
  t226 = (v9449 + v8919)
  t227 = (v9438 - v8919)
  t228 = (v9459 - v9153)
  t229 = concat(0x0, (((~(v7608) & ~(v7612)) == 1) ? 0x1 : 0x0))
  t230 = concat(0x0, ((((~(v7608) & ~(v7612)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9114)))
  t231 = (v9492 - v9451)
  t232 = zext<?>(v9503)
  t233 = (v9494 * v9504)
  t234 = (v9475 - v9517)
  t235 = (v9529 + v9521)
  t236 = (v9451 + v8768)
  t237 = (v9539 + v9517)
  t238 = (v9579 * v9587)
  t239 = -(v9589)
  t240 = (v9612 + v9604)
  t241 = (v9614 * v8917)
  t242 = (v8917 | v9587)
  t243 = (v9633 * v9332)
  t244 = (v9639 + v9635)
  t245 = (v8781 - v9649)
  t246 = (v9641 * v9665)
  t247 = (v9665 - v9649)
  t248 = (v9681 * v9626)
  t249 = (v9679 + v9697)
  t250 = (v9689 - v9697)
  t251 = (v9719 * v9727)
  t252 = (v9604 - v9622)
  t253 = (v9741 + v9733)
  t254 = (v9743 * v9727)
  t255 = (v9727 | v9504)
  t256 = (v9709 * v9769)
  t257 = (v9776 + v9701)
  t258 = (v9561 + v9788)
  t259 = (v9790 + 0x43a6f)
  t260 = (v9830 * v9332)
  t261 = (v9836 + v9832)
  t262 = (v9838 * v8382)
  t263 = (v9900 ^ v7358)
  t264 = (v9915 - v9917)
  t265 = (v9902 - v9917)
  t266 = (v9947 + v9939)
  t267 = (v9949 * v9626)
  t268 = (v9961 + v9957)
  t269 = (v9963 - v9957)
  t270 = (v9979 * v9769)
  t271 = (v9987 + v9971)
  t272 = (v9729 + v8261)
  t273 = (v10018 - v10010)
  t274 = (v10010 + v8768)
  t275 = (v10036 + v10028)
  t276 = (v10020 * v10046)
  t277 = (v10038 + v10048)
  t278 = (v9733 - v9751)
  t279 = (v10071 + v10079)
  t280 = (v10095 + v10087)
  t281 = (v10097 * v10046)
  t282 = (v10087 - v10105)
  t283 = (v10109 + v10079)
  t284 = (v10129 + v9589)
  t285 = (v10137 + v9622)
  t286 = (v10145 + v9751)
  t287 = (v10161 + v10105)
  t288 = (v10185 + v10177)
  t289 = (v10187 + v9798)
  t290 = (v10257 ^ v10255)
  t291 = concat(0x0, (((~(v10270) & ~(v10274)) == 1) ? 0x1 : 0x0))
  t292 = concat(0x0, (((~(v10289) & ~(v10293)) == 1) ? 0x1 : 0x0))
  t293 = concat(0x0, ((v10301 == 1) ? 0x1 : 0x0))
  t294 = concat(0x0, (((v10301 == 1) ? 0x1 : 0x0) | (((~(v10270) & ~(v10274)) == 1) ? 0x1 : 0x0)))
  t295 = zext<?>(v10330)
  t296 = (v10259 + v2315)
  t297 = (v10341 - v10333)
  t298 = (v10351 + v10343)
  t299 = (v10353 * v10331)
  t300 = (v10361 + v10333)
  t301 = (v10373 ^ v10255)
  t302 = (v10384 + v10375)
  t303 = zext<?>(v10974)
  t304 = zext<?>(v10977)
  t305 = (v10998 * v10978)
  t306 = (v11202 - v11194)
  t307 = (v11212 + v11204)
  t308 = (v11238 ^ v11236)
  t309 = (v11240 * v11236)
  t310 = (v11251 >> 0x3c)
  t311 = (v11260 >> 0x20)
  t312 = (v11262 >> (zext<64>(extract<7:0>(v11253)) & 0x3f))
  t313 = (v11278 ^ v11276)
  t314 = (v11280 * v11276)
  t315 = (v11291 >> 0x3c)
  t316 = (v11300 >> 0x20)
  t317 = (v11302 >> (zext<64>(extract<7:0>(v11293)) & 0x3f))
  t318 = (v11269 ^ v11247)
  t319 = (v11316 * v11236)
  t320 = (v11309 ^ v11287)
  t321 = (v11327 * v11276)
  t322 = (v11323 ^ v11334)
  t323 = (v11345 ^ v11338)
  t324 = (v11356 ^ v11354)
  t325 = (v11358 * v11354)
  t326 = (v11369 >> 0x3c)
  t327 = (v11378 >> 0x20)
  t328 = (v11380 >> (zext<64>(extract<7:0>(v11371)) & 0x3f))
  t329 = (v11387 ^ v11365)
  t330 = (v11394 * v11354)
  t331 = (v11401 ^ v11334)
  t332 = (v11412 ^ v11405)
  t333 = zext<?>(v11421)
  t334 = concat(extract<63:8>(v11422), (extract<7:0>(v10255) & (((~(v10270) & ~(v10274)) == 1) ? 0x1 : 0x0)))
  t335 = (v11431 - v11226)
  t336 = zext<?>(v11442)
  t337 = (v11433 * v11443)
  t338 = (v11414 | v11347)
  t339 = concat(extract<63:8>(v11443), ((v11465 == 1) ? 0x1 : 0x0))
  t340 = (v11471 ^ v11469)
  t341 = (v11473 * v11469)
  t342 = (v11484 >> 0x3c)
  t343 = (v11493 >> 0x20)
  t344 = (v11495 >> (zext<64>(extract<7:0>(v11486)) & 0x3f))
  t345 = (v11502 ^ v11480)
  t346 = (v11509 * v11469)
  t347 = concat(extract<63:8>(v11443), (((v11465 == 1) ? 0x1 : 0x0) & (((~(v10270) & ~(v10274)) == 1) ? 0x1 : 0x0)))
  t348 = (v11516 ^ v11334)
  t349 = concat(0x0, ((v11542 == 1) ? 0x1 : 0x0))
  t350 = zext<?>(v11549)
  t351 = zext<?>(v11552)
  t352 = (v11234 ^ v11573)
  t353 = (v11575 * v11573)
  t354 = (v11586 >> 0x3c)
  t355 = (v11595 >> 0x20)
  t356 = (v11597 >> (zext<64>(extract<7:0>(v11588)) & 0x3f))
  t357 = (v11604 ^ v11582)
  t358 = (v11611 * v11573)
  t359 = (v11618 ^ v11334)
  t360 = (v11629 - v11226)
  t361 = (v11631 - v11456)
  t362 = (v11647 + v11639)
  t363 = (v11649 * v11560)
  t364 = concat(extract<63:8>(v11334), (((~(v11676) & ~(v11680)) == 1) ? 0x1 : 0x0))
  t365 = zext<?>(v11923)
  t366 = concat(extract<63:8>(v11924), (extract<7:0>(v10255) & (((~(v11676) & ~(v11680)) == 1) ? 0x1 : 0x0)))
  t367 = (v11456 + v11657)
  t368 = (v11933 + v11226)
  t369 = (v11943 - v11935)
  t370 = zext<?>(v11954)
  t371 = (v11945 * v11955)
  t372 = concat(extract<63:8>(v11955), 0x0)
  t373 = (v12141 - v11226)
  t374 = (v12143 - v11456)
  t375 = (v12151 - v11657)
  t376 = (v12159 - v11968)
  t377 = (v12175 + v12167)
  t378 = (v11935 + v11724)
  t379 = (v12185 + v11968)
  t380 = (v12201 + v12193)
  t381 = (v12234 ^ v12236)
  t382 = concat(extract<63:8>(v12236), ~(extract<7:0>(v12236)))
  t383 = zext<?>(v12248)
  t384 = zext<?>(v12251)
  t385 = (v12252 | v10309)
  t386 = (v12266 * v12268)
  t387 = (v12268 - v12274)
  t388 = (v12284 | v12286)
  t389 = (v12297 | v12288)
  t390 = (v12304 * v12276)
  t391 = (v12270 - v12274)
  t392 = (v12311 + v12274)
  t393 = (v12315 - v12311)
  t394 = (v12276 - v12311)
  t395 = (v12325 * v12341)
  t396 = (v12323 + v12343)
  t397 = (v12333 - v12343)
  t398 = (v12447 + v12238)
  t399 = -(v12469)
  t400 = (v12449 + v12471)
  t401 = (v12479 * v12288)
  t402 = -(v12487)
  t403 = (v12499 + v12491)
  t404 = (v12501 * v12341)
  t405 = (v12513 - v12487)
  t406 = (v12521 - v12509)
  t407 = (v12537 + v12529)
  t408 = (v12547 + v12487)
  t409 = (v12555 + v12509)
  t410 = (v12571 + v12563)
  t411 = (v12604 + v11622)
  t412 = (v12606 * v12286)
  t413 = (v12620 + v12618)
  t414 = (v12630 + v12622)
  t415 = (v12632 + v12614)
  t416 = (v12673 * v10978)
  t417 = -(v12681)
  t418 = (v12693 + v12685)
  t419 = (v12715 + v12707)
  t420 = (v12717 * v12288)
  t421 = (v12707 - v12725)
  t422 = (v12737 + v12729)
  t423 = (v12739 * v12341)
  t424 = (v12729 - v12747)
  t425 = (v12759 + v12751)
  t426 = (v12773 + v12681)
  t427 = (v12789 + v12725)
  t428 = (v12797 + v12747)
  t429 = (v12821 + v12813)
  t430 = (v12823 + v12215)
  t431 = zext<?>(v13645)
  t432 = zext<?>(v13722)
  t433 = zext<?>(v13799)
  t434 = zext<?>(v13952)
  t435 = zext<?>(v14181)
  t436 = zext<?>(v14220)
  t437 = zext<?>(v14297)
  t438 = zext<?>(v14412)
  t439 = zext<?>(v14451)
  t440 = zext<?>(v14490)
  t441 = extract<63:56>(v2048)
  t442 = extract<55:48>(v2048)
  t443 = extract<47:40>(v2048)
  t444 = extract<39:32>(v2048)
  t445 = extract<31:24>(v2048)
  t446 = extract<23:16>(v2048)
  t447 = extract<15:8>(v2048)
  t448 = extract<63:56>(v2050)
  t449 = extract<55:48>(v2050)
  t450 = extract<47:40>(v2050)
  t451 = extract<39:32>(v2050)
  t452 = extract<31:24>(v2050)
  t453 = extract<23:16>(v2050)
  t454 = extract<15:8>(v2050)
  t455 = extract<63:56>(v2054)
  t456 = extract<55:48>(v2054)
  t457 = extract<47:40>(v2054)
  t458 = extract<39:32>(v2054)
  t459 = extract<31:24>(v2054)
  t460 = extract<23:16>(v2054)
  t461 = extract<15:8>(v2054)
  t462 = extract<63:56>(v2058)
  t463 = extract<55:48>(v2058)
  t464 = extract<47:40>(v2058)
  t465 = extract<39:32>(v2058)
  t466 = extract<31:24>(v2058)
  t467 = extract<23:16>(v2058)
  t468 = extract<15:8>(v2058)
  t469 = extract<63:56>(v2056)
  t470 = extract<55:48>(v2056)
  t471 = extract<47:40>(v2056)
  t472 = extract<39:32>(v2056)
  t473 = extract<31:24>(v2056)
  t474 = extract<23:16>(v2056)
  t475 = extract<15:8>(v2056)
  t476 = extract<63:56>(v2051)
  t477 = extract<55:48>(v2051)
  t478 = extract<47:40>(v2051)
  t479 = extract<39:32>(v2051)
  t480 = extract<31:24>(v2051)
  t481 = extract<23:16>(v2051)
  t482 = extract<15:8>(v2051)
  t483 = extract<63:56>(v2053)
  t484 = extract<55:48>(v2053)
  t485 = extract<47:40>(v2053)
  t486 = extract<39:32>(v2053)
  t487 = extract<31:24>(v2053)
  t488 = extract<23:16>(v2053)
  t489 = extract<15:8>(v2053)
  t490 = extract<63:56>(v2055)
  t491 = extract<55:48>(v2055)
  t492 = extract<47:40>(v2055)
  t493 = extract<39:32>(v2055)
  t494 = extract<31:24>(v2055)
  t495 = extract<23:16>(v2055)
  t496 = extract<15:8>(v2055)
  t497 = extract<63:56>(v2057)
  t498 = extract<55:48>(v2057)
  t499 = extract<47:40>(v2057)
  t500 = extract<39:32>(v2057)
  t501 = extract<31:24>(v2057)
  t502 = extract<23:16>(v2057)
  t503 = extract<15:8>(v2057)
  t504 = extract<63:56>(v2403)
  t505 = extract<55:48>(v2403)
  t506 = extract<47:40>(v2403)
  t507 = extract<39:32>(v2403)
  t508 = extract<31:24>(v2403)
  t509 = extract<23:16>(v2403)
  t510 = extract<15:8>(v2403)
  t511 = extract<63:56>(v2059)
  t512 = extract<55:48>(v2059)
  t513 = extract<47:40>(v2059)
  t514 = extract<39:32>(v2059)
  t515 = extract<31:24>(v2059)
  t516 = extract<23:16>(v2059)
  t517 = extract<15:8>(v2059)
  t518 = extract<63:56>(v2049)
  t519 = extract<55:48>(v2049)
  t520 = extract<47:40>(v2049)
  t521 = extract<39:32>(v2049)
  t522 = extract<31:24>(v2049)
  t523 = extract<23:16>(v2049)
  t524 = extract<15:8>(v2049)
  t525 = extract<63:56>(v3749)
  t526 = extract<55:48>(v3749)
  t527 = extract<47:40>(v3749)
  t528 = extract<39:32>(v3749)
  t529 = extract<31:24>(v3749)
  t530 = extract<23:16>(v3749)
  t531 = extract<15:8>(v3749)
  t532 = extract<63:56>(v3762)
  t533 = extract<55:48>(v3762)
  t534 = extract<47:40>(v3762)
  t535 = extract<39:32>(v3762)
  t536 = extract<31:24>(v3762)
  t537 = extract<23:16>(v3762)
  t538 = extract<15:8>(v3762)
  t539 = extract<63:56>(v3775)
  t540 = extract<55:48>(v3775)
  t541 = extract<47:40>(v3775)
  t542 = extract<39:32>(v3775)
  t543 = extract<31:24>(v3775)
  t544 = extract<23:16>(v3775)
  t545 = extract<15:8>(v3775)
  t546 = extract<63:56>(v3790)
  t547 = extract<55:48>(v3790)
  t548 = extract<47:40>(v3790)
  t549 = extract<39:32>(v3790)
  t550 = extract<31:24>(v3790)
  t551 = extract<23:16>(v3790)
  t552 = extract<15:8>(v3790)
  t553 = extract<63:56>(v3803)
  t554 = extract<55:48>(v3803)
  t555 = extract<47:40>(v3803)
  t556 = extract<39:32>(v3803)
  t557 = extract<31:24>(v3803)
  t558 = extract<23:16>(v3803)
  t559 = extract<15:8>(v3803)
  t560 = extract<63:56>(v3816)
  t561 = extract<55:48>(v3816)
  t562 = extract<47:40>(v3816)
  t563 = extract<39:32>(v3816)
  t564 = extract<31:24>(v3816)
  t565 = extract<23:16>(v3816)
  t566 = extract<15:8>(v3816)
  t567 = extract<63:56>(v4514)
  t568 = extract<55:48>(v4514)
  t569 = extract<47:40>(v4514)
  t570 = extract<39:32>(v4514)
  t571 = extract<31:24>(v4514)
  t572 = extract<23:16>(v4514)
  t573 = extract<15:8>(v4514)
  t574 = extract<63:56>(v4533)
  t575 = extract<55:48>(v4533)
  t576 = extract<47:40>(v4533)
  t577 = extract<39:32>(v4533)
  t578 = extract<31:24>(v4533)
  t579 = extract<23:16>(v4533)
  t580 = extract<15:8>(v4533)
  t581 = (v4626 - v4633)
  t582 = (extract<31:0>(v4645) & extract<31:0>(v4575))
  t583 = extract<63:56>(v4648)
  t584 = extract<55:48>(v4648)
  t585 = extract<47:40>(v4648)
  t586 = extract<39:32>(v4648)
  t587 = extract<31:24>(v4647)
  t588 = extract<23:16>(v4647)
  t589 = extract<15:8>(v4647)
  t590 = extract<63:56>(v5571)
  t591 = extract<55:48>(v5571)
  t592 = extract<47:40>(v5571)
  t593 = extract<39:32>(v5571)
  t594 = extract<31:24>(v5571)
  t595 = extract<23:16>(v5571)
  t596 = extract<15:8>(v5571)
  t597 = extract<63:56>(v4722)
  t598 = extract<55:48>(v4722)
  t599 = extract<47:40>(v4722)
  t600 = extract<39:32>(v4722)
  t601 = extract<31:24>(v4722)
  t602 = extract<23:16>(v4722)
  t603 = extract<15:8>(v4722)
  t604 = extract<63:56>(v5844)
  t605 = extract<55:48>(v5844)
  t606 = extract<47:40>(v5844)
  t607 = extract<39:32>(v5844)
  t608 = extract<31:24>(v5844)
  t609 = extract<23:16>(v5844)
  t610 = extract<15:8>(v5844)
  t611 = extract<63:56>(v5898)
  t612 = extract<55:48>(v5898)
  t613 = extract<47:40>(v5898)
  t614 = extract<39:32>(v5898)
  t615 = extract<31:24>(v5898)
  t616 = extract<23:16>(v5898)
  t617 = extract<15:8>(v5898)
  t618 = extract<63:56>(v5953)
  t619 = extract<55:48>(v5953)
  t620 = extract<47:40>(v5953)
  t621 = extract<39:32>(v5953)
  t622 = extract<31:24>(v5953)
  t623 = extract<23:16>(v5953)
  t624 = extract<15:8>(v5953)
  t625 = extract<63:56>(v5994)
  t626 = extract<55:48>(v5994)
  t627 = extract<47:40>(v5994)
  t628 = extract<39:32>(v5994)
  t629 = extract<31:24>(v5994)
  t630 = extract<23:16>(v5994)
  t631 = extract<15:8>(v5994)
  t632 = extract<63:56>(v6342)
  t633 = extract<55:48>(v6342)
  t634 = extract<47:40>(v6342)
  t635 = extract<39:32>(v6342)
  t636 = extract<31:24>(v6342)
  t637 = extract<23:16>(v6342)
  t638 = extract<15:8>(v6342)
  t639 = extract<63:56>(v6330)
  t640 = extract<55:48>(v6330)
  t641 = extract<47:40>(v6330)
  t642 = extract<39:32>(v6330)
  t643 = extract<31:24>(v6330)
  t644 = extract<23:16>(v6330)
  t645 = extract<15:8>(v6330)
  t646 = extract<63:56>(v6415)
  t647 = extract<55:48>(v6415)
  t648 = extract<47:40>(v6415)
  t649 = extract<39:32>(v6415)
  t650 = extract<31:24>(v6415)
  t651 = extract<23:16>(v6415)
  t652 = extract<15:8>(v6415)
  t653 = extract<63:56>(v6459)
  t654 = extract<55:48>(v6459)
  t655 = extract<47:40>(v6459)
  t656 = extract<39:32>(v6459)
  t657 = extract<31:24>(v6459)
  t658 = extract<23:16>(v6459)
  t659 = extract<15:8>(v6459)
  t660 = extract<63:56>(v6512)
  t661 = extract<55:48>(v6512)
  t662 = extract<47:40>(v6512)
  t663 = extract<39:32>(v6512)
  t664 = extract<31:24>(v6512)
  t665 = extract<23:16>(v6512)
  t666 = extract<15:8>(v6512)
  t667 = extract<63:56>(v6565)
  t668 = extract<55:48>(v6565)
  t669 = extract<47:40>(v6565)
  t670 = extract<39:32>(v6565)
  t671 = extract<31:24>(v6565)
  t672 = extract<23:16>(v6565)
  t673 = extract<15:8>(v6565)
  t674 = extract<63:56>(v6788)
  t675 = extract<55:48>(v6788)
  t676 = extract<47:40>(v6788)
  t677 = extract<39:32>(v6788)
  t678 = extract<31:24>(v6788)
  t679 = extract<23:16>(v6788)
  t680 = extract<15:8>(v6788)
  t681 = extract<63:56>(v6824)
  t682 = extract<55:48>(v6824)
  t683 = extract<47:40>(v6824)
  t684 = extract<39:32>(v6824)
  t685 = extract<31:24>(v6824)
  t686 = extract<23:16>(v6824)
  t687 = extract<15:8>(v6824)
  t688 = extract<63:56>(v7039)
  t689 = extract<55:48>(v7039)
  t690 = extract<47:40>(v7039)
  t691 = extract<39:32>(v7039)
  t692 = extract<31:24>(v7039)
  t693 = extract<23:16>(v7039)
  t694 = extract<15:8>(v7039)
  t695 = extract<63:56>(v7259)
  t696 = extract<55:48>(v7259)
  t697 = extract<47:40>(v7259)
  t698 = extract<39:32>(v7259)
  t699 = extract<31:24>(v7259)
  t700 = extract<23:16>(v7259)
  t701 = extract<15:8>(v7259)
  t702 = extract<63:56>(v7280)
  t703 = extract<55:48>(v7280)
  t704 = extract<47:40>(v7280)
  t705 = extract<39:32>(v7280)
  t706 = extract<31:24>(v7280)
  t707 = extract<23:16>(v7280)
  t708 = extract<15:8>(v7280)
  t709 = extract<63:56>(v7250)
  t710 = extract<55:48>(v7250)
  t711 = extract<47:40>(v7250)
  t712 = extract<39:32>(v7250)
  t713 = extract<31:24>(v7250)
  t714 = extract<23:16>(v7250)
  t715 = extract<15:8>(v7250)
  t716 = (v7358 - v7369)
  t717 = (v7358 - v7419)
  t718 = extract<63:56>(v7573)
  t719 = extract<55:48>(v7573)
  t720 = extract<47:40>(v7573)
  t721 = extract<39:32>(v7573)
  t722 = extract<31:24>(v7573)
  t723 = extract<23:16>(v7573)
  t724 = extract<15:8>(v7573)
  t725 = (v7358 - v7592)
  t726 = (v7358 - v7604)
  t727 = extract<63:56>(v7358)
  t728 = extract<55:48>(v7358)
  t729 = extract<47:40>(v7358)
  t730 = extract<39:32>(v7358)
  t731 = extract<31:24>(v7358)
  t732 = extract<23:16>(v7358)
  t733 = extract<15:8>(v7358)
  t734 = extract<31:0>(v7614)
  t735 = (((v7596 == 1) ? 0x1 : 0x0) | ~(extract<7:0>(v7614)))
  t736 = zext<?>(v7951)
  t737 = (v7952 & 0x1)
  t738 = extract<63:56>(v7963)
  t739 = extract<55:48>(v7963)
  t740 = extract<47:40>(v7963)
  t741 = extract<39:32>(v7963)
  t742 = extract<31:24>(v7955)
  t743 = extract<23:16>(v7955)
  t744 = extract<15:8>(v7955)
  t745 = extract<63:56>(v8246)
  t746 = extract<55:48>(v8246)
  t747 = extract<47:40>(v8246)
  t748 = extract<39:32>(v8246)
  t749 = extract<31:24>(v8246)
  t750 = extract<23:16>(v8246)
  t751 = extract<15:8>(v8246)
  t752 = extract<63:56>(v8382)
  t753 = extract<55:48>(v8382)
  t754 = extract<47:40>(v8382)
  t755 = extract<39:32>(v8382)
  t756 = extract<31:24>(v8382)
  t757 = extract<23:16>(v8382)
  t758 = extract<15:8>(v8382)
  t759 = extract<31:0>(v8676)
  t760 = (v8678 & extract<31:0>(v7386))
  t761 = extract<63:56>(v8682)
  t762 = extract<55:48>(v8682)
  t763 = extract<47:40>(v8682)
  t764 = extract<39:32>(v8682)
  t765 = extract<31:24>(v8681)
  t766 = extract<23:16>(v8681)
  t767 = extract<15:8>(v8681)
  t768 = extract<63:56>(v8768)
  t769 = extract<55:48>(v8768)
  t770 = extract<47:40>(v8768)
  t771 = extract<39:32>(v8768)
  t772 = extract<31:24>(v8768)
  t773 = extract<23:16>(v8768)
  t774 = extract<15:8>(v8768)
  t775 = extract<63:56>(v8783)
  t776 = extract<55:48>(v8783)
  t777 = extract<47:40>(v8783)
  t778 = extract<39:32>(v8783)
  t779 = extract<31:24>(v8783)
  t780 = extract<23:16>(v8783)
  t781 = extract<15:8>(v8783)
  t782 = extract<63:56>(v8796)
  t783 = extract<55:48>(v8796)
  t784 = extract<47:40>(v8796)
  t785 = extract<39:32>(v8796)
  t786 = extract<31:24>(v8796)
  t787 = extract<23:16>(v8796)
  t788 = extract<15:8>(v8796)
  t789 = extract<63:56>(v8809)
  t790 = extract<55:48>(v8809)
  t791 = extract<47:40>(v8809)
  t792 = extract<39:32>(v8809)
  t793 = extract<31:24>(v8809)
  t794 = extract<23:16>(v8809)
  t795 = extract<15:8>(v8809)
  t796 = extract<63:56>(v8833)
  t797 = extract<55:48>(v8833)
  t798 = extract<47:40>(v8833)
  t799 = extract<39:32>(v8833)
  t800 = extract<31:24>(v8833)
  t801 = extract<23:16>(v8833)
  t802 = extract<15:8>(v8833)
  t803 = extract<63:56>(v8848)
  t804 = extract<55:48>(v8848)
  t805 = extract<47:40>(v8848)
  t806 = extract<39:32>(v8848)
  t807 = extract<31:24>(v8848)
  t808 = extract<23:16>(v8848)
  t809 = extract<15:8>(v8848)
  t810 = (extract<31:0>(v8728) & extract<31:0>(v7386))
  t811 = extract<31:0>(v9114)
  t812 = (extract<7:0>(v9114) & (((~(v7430) & ~(v7434)) == 1) ? 0x1 : 0x0))
  t813 = zext<?>(v9138)
  t814 = extract<63:56>(v9140)
  t815 = extract<55:48>(v9140)
  t816 = extract<47:40>(v9140)
  t817 = extract<39:32>(v9140)
  t818 = extract<31:24>(v9139)
  t819 = extract<23:16>(v9139)
  t820 = extract<15:8>(v9139)
  t821 = ((((~(v7608) & ~(v7612)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9114))
  t822 = zext<?>(v9502)
  t823 = extract<63:56>(v9504)
  t824 = extract<55:48>(v9504)
  t825 = extract<47:40>(v9504)
  t826 = extract<39:32>(v9504)
  t827 = extract<31:24>(v9503)
  t828 = extract<23:16>(v9503)
  t829 = extract<15:8>(v9503)
  t830 = extract<63:56>(v9589)
  t831 = extract<55:48>(v9589)
  t832 = extract<47:40>(v9589)
  t833 = extract<39:32>(v9589)
  t834 = extract<31:24>(v9589)
  t835 = extract<23:16>(v9589)
  t836 = extract<15:8>(v9589)
  t837 = extract<63:56>(v9798)
  t838 = extract<55:48>(v9798)
  t839 = extract<47:40>(v9798)
  t840 = extract<39:32>(v9798)
  t841 = extract<31:24>(v9798)
  t842 = extract<23:16>(v9798)
  t843 = extract<15:8>(v9798)
  t844 = extract<63:56>(v9780)
  t845 = extract<55:48>(v9780)
  t846 = extract<47:40>(v9780)
  t847 = extract<39:32>(v9780)
  t848 = extract<31:24>(v9780)
  t849 = extract<23:16>(v9780)
  t850 = extract<15:8>(v9780)
  t851 = extract<63:56>(v9846)
  t852 = extract<55:48>(v9846)
  t853 = extract<47:40>(v9846)
  t854 = extract<39:32>(v9846)
  t855 = extract<31:24>(v9846)
  t856 = extract<23:16>(v9846)
  t857 = extract<15:8>(v9846)
  t858 = extract<63:56>(v9874)
  t859 = extract<55:48>(v9874)
  t860 = extract<47:40>(v9874)
  t861 = extract<39:32>(v9874)
  t862 = extract<31:24>(v9874)
  t863 = extract<23:16>(v9874)
  t864 = extract<15:8>(v9874)
  t865 = extract<63:56>(v9667)
  t866 = extract<55:48>(v9667)
  t867 = extract<47:40>(v9667)
  t868 = extract<39:32>(v9667)
  t869 = extract<31:24>(v9667)
  t870 = extract<23:16>(v9667)
  t871 = extract<15:8>(v9667)
  t872 = extract<63:56>(v9991)
  t873 = extract<55:48>(v9991)
  t874 = extract<47:40>(v9991)
  t875 = extract<39:32>(v9991)
  t876 = extract<31:24>(v9991)
  t877 = extract<23:16>(v9991)
  t878 = extract<15:8>(v9991)
  t879 = extract<63:56>(v10052)
  t880 = extract<55:48>(v10052)
  t881 = extract<47:40>(v10052)
  t882 = extract<39:32>(v10052)
  t883 = extract<31:24>(v10052)
  t884 = extract<23:16>(v10052)
  t885 = extract<15:8>(v10052)
  t886 = extract<63:56>(v10213)
  t887 = extract<55:48>(v10213)
  t888 = extract<47:40>(v10213)
  t889 = extract<39:32>(v10213)
  t890 = extract<31:24>(v10213)
  t891 = extract<23:16>(v10213)
  t892 = extract<15:8>(v10213)
  t893 = (v10255 - v10266)
  t894 = (v10255 - v10278)
  t895 = (v10255 - v10297)
  t896 = (((v10301 == 1) ? 0x1 : 0x0) | (((~(v10270) & ~(v10274)) == 1) ? 0x1 : 0x0))
  t897 = zext<?>(v10329)
  t898 = extract<63:56>(v10392)
  t899 = extract<55:48>(v10392)
  t900 = extract<47:40>(v10392)
  t901 = extract<39:32>(v10392)
  t902 = extract<31:24>(v10392)
  t903 = extract<23:16>(v10392)
  t904 = extract<15:8>(v10392)
  t905 = extract<31:0>(v10255)
  t906 = (v10974 & extract<31:0>(v10295))
  t907 = extract<63:56>(v10978)
  t908 = extract<55:48>(v10978)
  t909 = extract<47:40>(v10978)
  t910 = extract<39:32>(v10978)
  t911 = extract<31:24>(v10977)
  t912 = extract<23:16>(v10977)
  t913 = extract<15:8>(v10977)
  t914 = (extract<7:0>(v10255) & (((~(v10270) & ~(v10274)) == 1) ? 0x1 : 0x0))
  t915 = zext<?>(v11441)
  t916 = extract<63:56>(v11443)
  t917 = extract<55:48>(v11443)
  t918 = extract<47:40>(v11443)
  t919 = extract<39:32>(v11443)
  t920 = extract<31:24>(v11442)
  t921 = extract<23:16>(v11442)
  t922 = extract<15:8>(v11442)
  t923 = (v11527 - v11534)
  t924 = (((v11465 == 1) ? 0x1 : 0x0) & (((~(v10270) & ~(v10274)) == 1) ? 0x1 : 0x0))
  t925 = zext<?>(v11548)
  t926 = (extract<31:0>(v11546) & v11549)
  t927 = extract<63:56>(v11553)
  t928 = extract<55:48>(v11553)
  t929 = extract<47:40>(v11553)
  t930 = extract<39:32>(v11553)
  t931 = extract<31:24>(v11552)
  t932 = extract<23:16>(v11552)
  t933 = extract<15:8>(v11552)
  t934 = extract<63:56>(v10255)
  t935 = extract<55:48>(v10255)
  t936 = extract<47:40>(v10255)
  t937 = extract<39:32>(v10255)
  t938 = extract<31:24>(v10255)
  t939 = extract<23:16>(v10255)
  t940 = extract<15:8>(v10255)
  t941 = (v10255 - v11661)
  t942 = extract<63:56>(v11724)
  t943 = extract<55:48>(v11724)
  t944 = extract<47:40>(v11724)
  t945 = extract<39:32>(v11724)
  t946 = extract<31:24>(v11724)
  t947 = extract<23:16>(v11724)
  t948 = extract<15:8>(v11724)
  t949 = extract<63:56>(v11737)
  t950 = extract<55:48>(v11737)
  t951 = extract<47:40>(v11737)
  t952 = extract<39:32>(v11737)
  t953 = extract<31:24>(v11737)
  t954 = extract<23:16>(v11737)
  t955 = extract<15:8>(v11737)
  t956 = extract<63:56>(v11750)
  t957 = extract<55:48>(v11750)
  t958 = extract<47:40>(v11750)
  t959 = extract<39:32>(v11750)
  t960 = extract<31:24>(v11750)
  t961 = extract<23:16>(v11750)
  t962 = extract<15:8>(v11750)
  t963 = extract<63:56>(v11765)
  t964 = extract<55:48>(v11765)
  t965 = extract<47:40>(v11765)
  t966 = extract<39:32>(v11765)
  t967 = extract<31:24>(v11765)
  t968 = extract<23:16>(v11765)
  t969 = extract<15:8>(v11765)
  t970 = (extract<7:0>(v10255) & (((~(v11676) & ~(v11680)) == 1) ? 0x1 : 0x0))
  t971 = zext<?>(v11953)
  t972 = extract<63:56>(v11955)
  t973 = extract<55:48>(v11955)
  t974 = extract<47:40>(v11955)
  t975 = extract<39:32>(v11955)
  t976 = extract<31:24>(v11954)
  t977 = extract<23:16>(v11954)
  t978 = extract<15:8>(v11954)
  t979 = extract<63:56>(v12215)
  t980 = extract<55:48>(v12215)
  t981 = extract<47:40>(v12215)
  t982 = extract<39:32>(v12215)
  t983 = extract<31:24>(v12215)
  t984 = extract<23:16>(v12215)
  t985 = extract<15:8>(v12215)
  t986 = ~(extract<7:0>(v12236))
  t987 = zext<?>(v12247)
  t988 = (v12248 & 0x1)
  t989 = extract<63:56>(v12367)
  t990 = extract<55:48>(v12367)
  t991 = extract<47:40>(v12367)
  t992 = extract<39:32>(v12367)
  t993 = extract<31:24>(v12367)
  t994 = extract<23:16>(v12367)
  t995 = extract<15:8>(v12367)
  t996 = extract<63:56>(v12585)
  t997 = extract<55:48>(v12585)
  t998 = extract<47:40>(v12585)
  t999 = extract<39:32>(v12585)
  t1000 = extract<31:24>(v12585)
  t1001 = extract<23:16>(v12585)
  t1002 = extract<15:8>(v12585)
  t1003 = extract<63:56>(v12640)
  t1004 = extract<55:48>(v12640)
  t1005 = extract<47:40>(v12640)
  t1006 = extract<39:32>(v12640)
  t1007 = extract<31:24>(v12640)
  t1008 = extract<23:16>(v12640)
  t1009 = extract<15:8>(v12640)
  t1010 = extract<63:56>(v12865)
  t1011 = extract<55:48>(v12865)
  t1012 = extract<47:40>(v12865)
  t1013 = extract<39:32>(v12865)
  t1014 = extract<31:24>(v12865)
  t1015 = extract<23:16>(v12865)
  t1016 = extract<15:8>(v12865)
  t1017 = extract<63:56>(v12871)
  t1018 = extract<55:48>(v12871)
  t1019 = extract<47:40>(v12871)
  t1020 = extract<39:32>(v12871)
  t1021 = extract<31:24>(v12871)
  t1022 = extract<23:16>(v12871)
  t1023 = extract<15:8>(v12871)
  t1024 = extract<63:56>(v12877)
  t1025 = extract<55:48>(v12877)
  t1026 = extract<47:40>(v12877)
  t1027 = extract<39:32>(v12877)
  t1028 = extract<31:24>(v12877)
  t1029 = extract<23:16>(v12877)
  t1030 = extract<15:8>(v12877)
  t1031 = extract<63:56>(v12885)
  t1032 = extract<55:48>(v12885)
  t1033 = extract<47:40>(v12885)
  t1034 = extract<39:32>(v12885)
  t1035 = extract<31:24>(v12885)
  t1036 = extract<23:16>(v12885)
  t1037 = extract<15:8>(v12885)
  t1038 = extract<63:56>(v12915)
  t1039 = extract<55:48>(v12915)
  t1040 = extract<47:40>(v12915)
  t1041 = extract<39:32>(v12915)
  t1042 = extract<31:24>(v12915)
  t1043 = extract<23:16>(v12915)
  t1044 = extract<15:8>(v12915)
  t1045 = extract<63:56>(v12895)
  t1046 = extract<55:48>(v12895)
  t1047 = extract<47:40>(v12895)
  t1048 = extract<39:32>(v12895)
  t1049 = extract<31:24>(v12895)
  t1050 = extract<23:16>(v12895)
  t1051 = extract<15:8>(v12895)
  t1052 = extract<63:56>(v12899)
  t1053 = extract<55:48>(v12899)
  t1054 = extract<47:40>(v12899)
  t1055 = extract<39:32>(v12899)
  t1056 = extract<31:24>(v12899)
  t1057 = extract<23:16>(v12899)
  t1058 = extract<15:8>(v12899)
  t1059 = extract<63:56>(v12901)
  t1060 = extract<55:48>(v12901)
  t1061 = extract<47:40>(v12901)
  t1062 = extract<39:32>(v12901)
  t1063 = extract<31:24>(v12901)
  t1064 = extract<23:16>(v12901)
  t1065 = extract<15:8>(v12901)
  t1066 = extract<63:56>(v12907)
  t1067 = extract<55:48>(v12907)
  t1068 = extract<47:40>(v12907)
  t1069 = extract<39:32>(v12907)
  t1070 = extract<31:24>(v12907)
  t1071 = extract<23:16>(v12907)
  t1072 = extract<15:8>(v12907)
  t1073 = extract<63:56>(v13287)
  t1074 = extract<55:48>(v13287)
  t1075 = extract<47:40>(v13287)
  t1076 = extract<39:32>(v13287)
  t1077 = extract<31:24>(v13287)
  t1078 = extract<23:16>(v13287)
  t1079 = extract<15:8>(v13287)
  t1080 = extract<63:56>(v12917)
  t1081 = extract<55:48>(v12917)
  t1082 = extract<47:40>(v12917)
  t1083 = extract<39:32>(v12917)
  t1084 = extract<31:24>(v12917)
  t1085 = extract<23:16>(v12917)
  t1086 = extract<15:8>(v12917)
  t1087 = extract<63:56>(v12921)
  t1088 = extract<55:48>(v12921)
  t1089 = extract<47:40>(v12921)
  t1090 = extract<39:32>(v12921)
  t1091 = extract<31:24>(v12921)
  t1092 = extract<23:16>(v12921)
  t1093 = extract<15:8>(v12921)
  t1094 = concat(v12978, v12979, v12980, v12981, v12982, v12983, v12984, v12985, v12959, v12960, v12961, v12962, v12963, v12964, v12965, v12966)
  t1095 = concat(v13008, v13009, v13010, v13011, v13012, v13013, v13014, v13015, v12989, v12990, v12991, v12992, v12993, v12994, v12995, v12996)
  t1096 = concat(v13049, v13050, v13051, v13052, v13053, v13054, v13055, v13056, v13038, v13039, v13040, v13041, v13042, v13043, v13044, v13045)
  t1097 = concat(v13155, v13156, v13157, v13158, v13159, v13160, v13161, v13162, v13117, v13118, v13119, v13120, v13121, v13122, v13123, v13124)
  t1098 = concat(v13345, v13346, v13347, v13348, v13349, v13350, v13351, v13352, v13334, v13335, v13336, v13337, v13338, v13339, v13340, v13341)
  t1099 = concat(v13367, v13368, v13369, v13370, v13371, v13372, v13373, v13374, v13356, v13357, v13358, v13359, v13360, v13361, v13362, v13363)
  t1100 = concat(v13408, v13409, v13410, v13411, v13412, v13413, v13414, v13415, v13389, v13390, v13391, v13392, v13393, v13394, v13395, v13396)
  t1101 = concat(v13468, v13469, v13470, v13471, v13472, v13473, v13474, v13475, v13449, v13450, v13451, v13452, v13453, v13454, v13455, v13456)
  t1102 = concat(v13498, v13499, v13500, v13501, v13502, v13503, v13504, v13505, v13479, v13480, v13481, v13482, v13483, v13484, v13485, v13486)
  t1103 = concat(v13509, v13510, v13511, v13512, v13513, v13514, v13515, v13516, v13490, v13491, v13492, v13493, v13494, v13495, v13496, v13497)
  t1104 = extract<63:56>(v14628)
  t1105 = extract<55:48>(v14628)
  t1106 = extract<47:40>(v14628)
  t1107 = extract<39:32>(v14628)
  t1108 = extract<31:24>(v14628)
  t1109 = extract<23:16>(v14628)
  t1110 = extract<15:8>(v14628)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14230fda0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140aa1190: mov rbp, rsp
    rbp = v2770;

    // 0x140aa119a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140aa11a6: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140aa11ae: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140aa11e6: mov r10, rcx
    r10 = v2849;

    // 0x140aa11f7: mov rax, r8
    rax = v2866;

    // 0x140aa120a: imul rcx, r10
    rcx = v2886;

    // 0x140aa121e: mov r10, rdx
    r10 = v2807;

    // 0x140aa1276: mov rbx, rsi
    rbx = v2805;

    // 0x140aa1279: xor rbx, rax
    rbx = v2999;

    // 0x140aa1280: mov rcx, rbx
    rcx = v3010;

    // 0x140aa1287: mov rdx, rbx
    rdx = v3010;

    // 0x140aa129e: mov r14, rsi
    r14 = v2805;

    // 0x140aa12a1: xor r14, rbx
    r14 = v3046;

    // 0x140aa12a8: mov rcx, r14
    rcx = v3057;

    // 0x140aa12af: mov r15, r14
    r15 = v3057;

    // 0x140aa12c7: mov rax, rdx
    rax = v3086;

    // 0x140aa12ea: mov r14, rsi
    r14 = v2805;

    // 0x140aa12ed: xor r14, rbx
    r14 = v3139;

    // 0x140aa12f4: mov rcx, r14
    rcx = v3150;

    // 0x140aa12fb: mov r15, r14
    r15 = v3150;

    // 0x140aa1333: mov r15, rsi
    r15 = v2805;

    // 0x140aa133a: xor r15, r14
    r15 = v3237;

    // 0x140aa1341: mov rcx, r15
    rcx = v3259;

    // 0x140aa134f: mov r12, r15
    r12 = v3259;

    // 0x140aa138e: mov r12, rax
    r12 = v3356;

    // 0x140aa1391: mov r13, rax
    r13 = v3356;

    // 0x140aa1394: xor r12, r14
    r12 = v3358;

    // 0x140aa139b: mov rcx, r12
    rcx = v3371;

    // 0x140aa13a2: mov rdi, r12
    rdi = v3371;

    // 0x140aa13bd: xor rax, r12
    rax = v3411;

    // 0x140aa13c4: mov rcx, rax
    rcx = v3420;

    // 0x140aa13cb: mov r14, rax
    r14 = v3420;

    // 0x140aa13e9: mov rax, r13
    rax = v3362;

    // 0x140aa13f0: xor rax, rsi
    rax = v3467;

    // 0x140aa13f7: mov rcx, rax
    rcx = v3489;

    // 0x140aa13fe: mov r12, rax
    r12 = v3489;

    // 0x140aa1433: or rax, rcx
    rax = v3520;

    // 0x140aa1443: mov r14, r13
    r14 = v3362;

    // 0x140aa1446: xor r14, rsi
    r14 = v3574;

    // 0x140aa144d: mov rcx, r14
    rcx = v3585;

    // 0x140aa1454: mov r12, r14
    r12 = v3585;

    // 0x140aa1490: or rdx, qword ptr [rbp - 0x30]
    rdx = v3137;

    // 0x140aa1497: or rdx, r15
    rdx = v3682;

    // 0x140aa14a7: imul rax, rdx
    rax = v3703;

    // 0x140aa14b8: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x140aa14ce: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x140aa14d8: mov r15, qword ptr [rax + 8]
    r15 = v2048;

    // 0x140aa14e3: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x140aa14eb: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x140aa14f9: mov r12, qword ptr [rax + 0xc0]
    r12 = v2390;

    // 0x140aa1500: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x140aa150e: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x140aa1519: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x140aa1527: mov rbx, qword ptr [rax + 0x170]
    rbx = v2049;

    // 0x140aa1549: mov rcx, r8
    rcx = v2866;

    // 0x140aa155c: mov r14, qword ptr [rbp - 0x20]
    r14 = v2849;

    // 0x140aa1560: imul rdx, r14
    rdx = v3865;

    // 0x140aa1564: mov r9, qword ptr [rbp - 0x28]
    r9 = v2792;

    // 0x140aa1578: mov r11, qword ptr [rbp - 0x90]
    r11 = v2937;

    // 0x140aa1590: mov rsi, rdx
    rsi = v3901;

    // 0x140aa15a7: mov rcx, r8
    rcx = v2866;

    // 0x140aa15ba: imul rdx, r14
    rdx = v3956;

    // 0x140aa15df: mov rcx, r8
    rcx = v2866;

    // 0x140aa15f2: imul rdx, r14
    rdx = v4018;

    // 0x140aa1638: imul rcx, r14
    rcx = v4091;

    // 0x140aa16a5: imul rsi, rcx
    rsi = v4210;

    // 0x140aa16b6: imul rdx, r15
    rdx = t1;

    // 0x140aa16c4: mov r8, rdx
    r8 = v4243;

    // 0x140aa16c7: xor r8, rdi
    r8 = t2;

    // 0x140aa16ca: imul r8, rdi
    r8 = t3;

    // 0x140aa16ce: mov rcx, r8
    rcx = v4258;

    // 0x140aa16d1: shr rcx, 0x3c
    rcx = t4;

    // 0x140aa16d5: mov r9, r8
    r9 = v4258;

    // 0x140aa16d8: shr r9, 0x20
    r9 = t5;

    // 0x140aa16dc: shr r9, cl
    r9 = t6;

    // 0x140aa16e2: xor r9, r8
    r9 = t7;

    // 0x140aa16e5: imul r9, rdi
    r9 = t8;

    // 0x140aa16e9: mov r15, r9
    r15 = v4302;

    // 0x140aa16f6: mov r8, rdx
    r8 = v4243;

    // 0x140aa16f9: xor r8, rdi
    r8 = t9;

    // 0x140aa16fc: imul r8, rdi
    r8 = t10;

    // 0x140aa1700: mov rcx, r8
    rcx = v4319;

    // 0x140aa1703: shr rcx, 0x3c
    rcx = t11;

    // 0x140aa1707: mov rsi, r8
    rsi = v4319;

    // 0x140aa170a: shr rsi, 0x20
    rsi = t12;

    // 0x140aa170e: shr rsi, cl
    rsi = t13;

    // 0x140aa1711: xor rsi, r8
    rsi = t14;

    // 0x140aa171e: mov r10, rdx
    r10 = v4243;

    // 0x140aa1721: xor r10, r9
    r10 = t15;

    // 0x140aa1724: imul r10, r9
    r10 = t16;

    // 0x140aa1728: mov rcx, r10
    rcx = v4366;

    // 0x140aa172b: shr rcx, 0x3c
    rcx = t17;

    // 0x140aa172f: mov r8, r10
    r8 = v4366;

    // 0x140aa1732: shr r8, 0x20
    r8 = t18;

    // 0x140aa1736: shr r8, cl
    r8 = t19;

    // 0x140aa1739: imul rsi, rdi
    rsi = t20;

    // 0x140aa173d: xor r8, r10
    r8 = t21;

    // 0x140aa1740: imul r8, r9
    r8 = t22;

    // 0x140aa1744: xor r8, rsi
    r8 = t23;

    // 0x140aa1751: mov r9, rdx
    r9 = v4243;

    // 0x140aa1754: xor r9, rdi
    r9 = t24;

    // 0x140aa1757: imul r9, rdi
    r9 = t25;

    // 0x140aa175b: mov rcx, r9
    rcx = v4428;

    // 0x140aa175e: shr rcx, 0x3c
    rcx = t26;

    // 0x140aa1762: mov r10, r9
    r10 = v4428;

    // 0x140aa1765: shr r10, 0x20
    r10 = t27;

    // 0x140aa1769: shr r10, cl
    r10 = t28;

    // 0x140aa1776: xor rcx, r8
    rcx = t29;

    // 0x140aa1779: xor r10, r9
    r10 = t30;

    // 0x140aa177c: imul r10, rdi
    r10 = t31;

    // 0x140aa1780: xor r10, rsi
    r10 = t32;

    // 0x140aa178d: xor r8, r10
    r8 = t33;

    // 0x140aa17a4: add rbx, rdi
    rbx = t34;

    // 0x140aa17ae: xor r15, rsi
    r15 = t35;

    // 0x140aa17c2: add rdi, r15
    rdi = t36;

    // 0x140aa17c7: or r8, rcx
    r8 = t37;

    // 0x140aa17ca: sete bl
    rbx = t38;

    // 0x140aa17d7: xor rdx, r8
    rdx = t39;

    // 0x140aa17da: imul rdx, r8
    rdx = t40;

    // 0x140aa17de: mov rcx, rdx
    rcx = v4586;

    // 0x140aa17e1: shr rcx, 0x3c
    rcx = t41;

    // 0x140aa17e5: mov r9, rdx
    r9 = v4586;

    // 0x140aa17e8: shr r9, 0x20
    r9 = t42;

    // 0x140aa17ec: shr r9, cl
    r9 = t43;

    // 0x140aa17ef: xor r9, rdx
    r9 = t44;

    // 0x140aa17f2: imul r9, r8
    r9 = t45;

    // 0x140aa17f6: xor r9, rsi
    r9 = t46;

    // 0x140aa180b: sete cl
    rcx = t47;

    // 0x140aa180e: and ecx, ebx
    rcx = t48;

    // 0x140aa1810: mov rdx, rcx
    rdx = v4648;

    // 0x140aa1825: imul rdi, rdx
    rdi = t49;

    // 0x140aa182c: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2916;

    // 0x140aa1840: sub rdx, rdi
    rdx = t50;

    // 0x140aa184a: imul rdx, rcx
    rdx = v4689;

    // 0x140aa184e: add rdx, rdi
    rdx = t51;

    // 0x140aa1851: mov r15, rdx
    r15 = v4714;

    // 0x140aa1877: mov rdi, rax
    rdi = v4761;

    // 0x140aa1881: mov rcx, rdi
    rcx = v4774;

    // 0x140aa1888: mov r8, rdi
    r8 = v4774;

    // 0x140aa189c: mov r10, rax
    r10 = v4761;

    // 0x140aa18a6: mov rcx, r10
    rcx = v4814;

    // 0x140aa18ad: mov rdx, r10
    rdx = v4814;

    // 0x140aa18c8: mov rdi, r8
    rdi = v4865;

    // 0x140aa18cb: sub rdi, r15
    rdi = t52;

    // 0x140aa18d8: mov r10, rax
    r10 = v4761;

    // 0x140aa18e2: mov rcx, r10
    rcx = v4893;

    // 0x140aa18e9: mov rsi, r10
    rsi = v4893;

    // 0x140aa18fd: add r11, rdi
    r11 = t53;

    // 0x140aa1914: mov r9, rax
    r9 = v4761;

    // 0x140aa191e: mov rcx, r9
    rcx = v4961;

    // 0x140aa1925: mov r10, r9
    r10 = v4961;

    // 0x140aa196a: mov rcx, rax
    rcx = v5044;

    // 0x140aa1971: mov rdi, rax
    rdi = v5044;

    // 0x140aa1988: mov r13, r14
    r13 = v3873;

    // 0x140aa19a5: mov rbx, rcx
    rbx = v5116;

    // 0x140aa19b6: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2805;

    // 0x140aa19ba: mov r9, rdi
    r9 = v5138;

    // 0x140aa19bd: xor r9, rsi
    r9 = v5136;

    // 0x140aa19c4: mov rcx, r9
    rcx = v5149;

    // 0x140aa19cb: mov rax, r9
    rax = v5149;

    // 0x140aa19df: mov r10, rdi
    r10 = v5138;

    // 0x140aa19e2: xor r10, r14
    r10 = v5178;

    // 0x140aa19e9: mov rcx, r10
    rcx = v5189;

    // 0x140aa19f0: mov rdx, r10
    rdx = v5189;

    // 0x140aa1a22: mov r9, rdi
    r9 = v5138;

    // 0x140aa1a25: xor r9, rax
    r9 = v5256;

    // 0x140aa1a2c: mov rcx, r9
    rcx = v5267;

    // 0x140aa1a33: mov r10, r9
    r10 = v5267;

    // 0x140aa1a6b: mov r9, rdi
    r9 = v5138;

    // 0x140aa1a6e: mov rbx, rdi
    rbx = v5138;

    // 0x140aa1a71: xor r9, rsi
    r9 = v5343;

    // 0x140aa1a78: mov rcx, r9
    rcx = v5356;

    // 0x140aa1a7f: mov r10, r9
    r10 = v5356;

    // 0x140aa1aa6: mov rdi, rsi
    rdi = v5420;

    // 0x140aa1ab3: mov r9, rbx
    r9 = v5347;

    // 0x140aa1ab6: xor r9, rsi
    r9 = v5424;

    // 0x140aa1abd: mov rcx, r9
    rcx = v5435;

    // 0x140aa1ac4: mov r10, r9
    r10 = v5435;

    // 0x140aa1ae8: mov rax, r10
    rax = v5495;

    // 0x140aa1aeb: sub rax, r15
    rax = t54;

    // 0x140aa1aee: sub rax, r11
    rax = v5515;

    // 0x140aa1afb: add rsi, rax
    rsi = t55;

    // 0x140aa1b05: mov r13, r12
    r13 = v4678;

    // 0x140aa1b18: add rdx, r15
    rdx = v4722;

    // 0x140aa1b33: sub r9, rdx
    r9 = t56;

    // 0x140aa1b3d: imul r9, rax
    r9 = v5603;

    // 0x140aa1b41: mov rax, qword ptr [rbp - 0x48]
    rax = v3217;

    // 0x140aa1b51: mov r10, qword ptr [rbp - 0x68]
    r10 = v3341;

    // 0x140aa1b62: xor rbx, rax
    rbx = v5657;

    // 0x140aa1b69: mov rcx, rbx
    rcx = v5666;

    // 0x140aa1b70: mov rdi, rbx
    rdi = v5666;

    // 0x140aa1b77: shr rdi, cl
    rdi = v5681;

    // 0x140aa1b89: mov rax, rdi
    rax = v5706;

    // 0x140aa1b8c: sub rax, r15
    rax = t57;

    // 0x140aa1b8f: sub rax, r11
    rax = v5726;

    // 0x140aa1b92: sub rax, rsi
    rax = v5734;

    // 0x140aa1b95: mov rbx, rsi
    rbx = v5541;

    // 0x140aa1b98: sub rax, r9
    rax = t58;

    // 0x140aa1ba5: add r12, rax
    r12 = t59;

    // 0x140aa1ba8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3362;

    // 0x140aa1bac: xor rdx, r14
    rdx = v5178;

    // 0x140aa1bb3: mov rcx, rdx
    rcx = v5779;

    // 0x140aa1bba: mov rax, rdx
    rax = v5779;

    // 0x140aa1bdc: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4533;

    // 0x140aa1be3: sub rdx, rsi
    rdx = t60;

    // 0x140aa1be6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4697;

    // 0x140aa1bea: imul rdx, rdi
    rdx = v5830;

    // 0x140aa1bee: lea rcx, [rsi + rdx]
    rcx = t61;

    // 0x140aa1bf6: sub r8, rcx
    r8 = t62;

    // 0x140aa1c03: add rcx, r8
    rcx = t63;

    // 0x140aa1c10: mov r8, r13
    r8 = v5547;

    // 0x140aa1c16: mov r14, qword ptr [rbp - 0x10]
    r14 = v3762;

    // 0x140aa1c1a: mov r13, qword ptr [rbp - 0x40]
    r13 = v3788;

    // 0x140aa1c1e: sub r14, r13
    r14 = t64;

    // 0x140aa1c21: sub r14, r11
    r14 = t65;

    // 0x140aa1c2f: mov r11, qword ptr [rbp - 8]
    r11 = v5116;

    // 0x140aa1c3b: add rdx, rcx
    rdx = v5840;

    // 0x140aa1c4c: imul r15, qword ptr [rbp - 0x28]
    r15 = t66;

    // 0x140aa1c51: add r15, r13
    r15 = t67;

    // 0x140aa1c54: sub r13, rsi
    r13 = t68;

    // 0x140aa1c57: sub r13, rdx
    r13 = t69;

    // 0x140aa1c5e: add r13, rax
    r13 = t70;

    // 0x140aa1c61: sub rax, qword ptr [rbp - 0xc8]
    rax = t71;

    // 0x140aa1c68: sub rax, qword ptr [rbp - 0xb0]
    rax = v6021;

    // 0x140aa1c6f: sub rax, rbx
    rax = v6029;

    // 0x140aa1c7a: sub rax, r9
    rax = t72;

    // 0x140aa1c7d: sub rax, r12
    rax = v6060;

    // 0x140aa1c8a: add rcx, rax
    rcx = t73;

    // 0x140aa1c8d: mov rax, qword ptr [rbp - 0xc0]
    rax = v5571;

    // 0x140aa1c94: add rax, qword ptr [rbp - 0xa8]
    rax = t74;

    // 0x140aa1c9b: add rax, r9
    rax = t75;

    // 0x140aa1c9e: add rax, r12
    rax = v6096;

    // 0x140aa1ca1: mov r12, qword ptr [rbp - 0x98]
    r12 = v3657;

    // 0x140aa1ca8: imul rcx, r12
    rcx = v6078;

    // 0x140aa1cac: add rax, rcx
    rax = t76;

    // 0x140aa1caf: mov r9, rax
    r9 = v6118;

    // 0x140aa1cbc: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3749;

    // 0x140aa1cc3: imul rcx, rsi
    rcx = t77;

    // 0x140aa1cc7: mov rax, qword ptr [rbp - 0x60]
    rax = v3803;

    // 0x140aa1ccb: sub rcx, rax
    rcx = t78;

    // 0x140aa1cce: mov rdx, rdi
    rdx = v5838;

    // 0x140aa1cd1: imul rdx, rcx
    rdx = v6138;

    // 0x140aa1cd5: sub rsi, rax
    rsi = t79;

    // 0x140aa1cd8: add rax, rdx
    rax = t80;

    // 0x140aa1cdb: sub rsi, rdx
    rsi = t81;

    // 0x140aa1cde: sub rcx, rdx
    rcx = t82;

    // 0x140aa1ce1: mov rdx, r11
    rdx = v5936;

    // 0x140aa1ce8: add rax, rdx
    rax = v6160;

    // 0x140aa1ceb: sub rcx, rdx
    rcx = v6176;

    // 0x140aa1cee: sub rsi, rdx
    rsi = v6168;

    // 0x140aa1cf1: mov r14, qword ptr [rbp - 0x70]
    r14 = v5466;

    // 0x140aa1cf9: add rax, rcx
    rax = v6190;

    // 0x140aa1cfc: sub rsi, rcx
    rsi = v6206;

    // 0x140aa1cff: mov rdx, rsi
    rdx = v6228;

    // 0x140aa1d0c: mov rcx, r8
    rcx = v5877;

    // 0x140aa1d47: or r8, qword ptr [rbp - 0x30]
    r8 = v2972;

    // 0x140aa1d4b: or r12, r10
    r12 = v6112;

    // 0x140aa1d4e: or r8, r12
    r8 = v6305;

    // 0x140aa1d55: imul rdx, r12
    rdx = v6236;

    // 0x140aa1d59: add rdx, rax
    rdx = t83;

    // 0x140aa1d66: lea rax, [rsi + r9]
    rax = t84;

    // 0x140aa1d6a: add rax, 0xded6b
    rax = t85;

    // 0x140aa1d74: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2673;

    // 0x140aa1d8c: add rdx, qword ptr [rbp - 0x10]
    rdx = t86;

    // 0x140aa1da8: imul r9, qword ptr [rbp - 0x28]
    r9 = t87;

    // 0x140aa1dad: lea rax, [r9 + rsi]
    rax = t88;

    // 0x140aa1db1: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4697;

    // 0x140aa1db5: imul rax, rsi
    rax = v6411;

    // 0x140aa1dbd: mov rax, rsi
    rax = v6413;

    // 0x140aa1dc0: or rax, r14
    rax = v6430;

    // 0x140aa1dc6: mov rsi, qword ptr [rbp - 8]
    rsi = v5116;

    // 0x140aa1dca: or r12, rsi
    r12 = v6439;

    // 0x140aa1dcd: imul rdx, r12
    rdx = v6387;

    // 0x140aa1dd1: add rcx, rdx
    rcx = t89;

    // 0x140aa1dd8: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3775;

    // 0x140aa1ddf: sub rdx, rdi
    rdx = t90;

    // 0x140aa1dec: add rcx, rdx
    rcx = t91;

    // 0x140aa1dfc: imul rcx, r8
    rcx = v6490;

    // 0x140aa1e00: add rdx, rcx
    rdx = t92;

    // 0x140aa1e0a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3790;

    // 0x140aa1e11: sub rdx, rbx
    rdx = t93;

    // 0x140aa1e1e: add rcx, rdx
    rcx = t94;

    // 0x140aa1e2e: imul rcx, r12
    rcx = v6543;

    // 0x140aa1e32: add rdx, rcx
    rdx = t95;

    // 0x140aa1e46: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2805;

    // 0x140aa1e4e: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v4495;

    // 0x140aa1e55: add rdx, rbx
    rdx = v6592;

    // 0x140aa1e58: or rax, rsi
    rax = v6432;

    // 0x140aa1e5b: imul rax, rdx
    rax = v6594;

    // 0x140aa1e5f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2937;

    // 0x140aa1e79: add rcx, rbx
    rcx = v6592;

    // 0x140aa1e7c: mov r14, qword ptr [rbp - 0x20]
    r14 = v5611;

    // 0x140aa1e84: sub rcx, rdi
    rcx = v6641;

    // 0x140aa1e8a: sub rdx, rdi
    rdx = v6594;

    // 0x140aa1e90: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3901;

    // 0x140aa1e9a: add rax, rdi
    rax = v6651;

    // 0x140aa1e9d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5650;

    // 0x140aa1ea5: sub rdx, rcx
    rdx = v6679;

    // 0x140aa1ea8: add rax, rcx
    rax = v6707;

    // 0x140aa1eab: mov r11, qword ptr [rbp - 0x98]
    r11 = v3657;

    // 0x140aa1eb6: add rax, rdx
    rax = v6729;

    // 0x140aa1ec0: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3816;

    // 0x140aa1ec7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6269;

    // 0x140aa1ecb: sub rcx, rdx
    rcx = t96;

    // 0x140aa1ed8: add rax, rcx
    rax = t97;

    // 0x140aa1edb: imul rax, r8
    rax = v6766;

    // 0x140aa1eec: add rcx, rax
    rcx = t98;

    // 0x140aa1ef6: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3721;

    // 0x140aa1f04: imul r12, qword ptr [rbp - 0xf0]
    r12 = v4514;

    // 0x140aa1f0c: add r12, rbx
    r12 = t99;

    // 0x140aa1f16: mov r12, r10
    r12 = v6361;

    // 0x140aa1f19: mov rax, qword ptr [rbp - 0x88]
    rax = v4533;

    // 0x140aa1f20: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5953;

    // 0x140aa1f24: add rax, rcx
    rax = t100;

    // 0x140aa1f27: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5495;

    // 0x140aa1f2e: sub rdx, rax
    rdx = t101;

    // 0x140aa1f3b: add rcx, rdx
    rcx = t102;

    // 0x140aa1f3e: mov r10, qword ptr [rbp - 0x70]
    r10 = v5466;

    // 0x140aa1f46: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5994;

    // 0x140aa1f4a: sub rsi, rcx
    rsi = v6883;

    // 0x140aa1f57: add rdx, rsi
    rdx = t103;

    // 0x140aa1f5a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5706;

    // 0x140aa1f5e: sub rsi, rax
    rsi = t104;

    // 0x140aa1f61: mov rbx, r14
    rbx = v6649;

    // 0x140aa1f64: imul rdx, r14
    rdx = v6895;

    // 0x140aa1f68: sub rsi, rcx
    rsi = v6905;

    // 0x140aa1f6b: sub rsi, rdx
    rsi = t105;

    // 0x140aa1f78: add rax, rsi
    rax = t106;

    // 0x140aa1f7f: sub r13, rcx
    r13 = v6013;

    // 0x140aa1f82: sub r13, rdx
    r13 = t107;

    // 0x140aa1f85: sub r13, rax
    r13 = v6957;

    // 0x140aa1f92: add rsi, r13
    rsi = t108;

    // 0x140aa1f95: mov r14, qword ptr [rbp - 0x58]
    r14 = v5844;

    // 0x140aa1f99: add r14, qword ptr [rbp - 0xa8]
    r14 = t109;

    // 0x140aa1fa0: add r14, qword ptr [rbp - 0x50]
    r14 = v6985;

    // 0x140aa1fa4: add r14, rcx
    r14 = v6993;

    // 0x140aa1fa7: add r14, rdx
    r14 = t110;

    // 0x140aa1faa: add r14, rax
    r14 = v7009;

    // 0x140aa1fb7: add rax, r14
    rax = t111;

    // 0x140aa1fba: imul rsi, r11
    rsi = v6975;

    // 0x140aa1fbe: add rax, rsi
    rax = t112;

    // 0x140aa1fc9: mov r14, qword ptr [rbp - 0x10]
    r14 = v6415;

    // 0x140aa1fcd: sub r9, r14
    r9 = t113;

    // 0x140aa1fda: add rax, r9
    rax = t114;

    // 0x140aa1fe2: sub r9, rax
    r9 = v7060;

    // 0x140aa1fef: add rcx, r9
    rcx = t115;

    // 0x140aa1ff6: sub r9, rcx
    r9 = v7082;

    // 0x140aa1ff9: mov r10, rcx
    r10 = v7100;

    // 0x140aa2006: add rcx, r9
    rcx = t116;

    // 0x140aa2009: imul rcx, rbx
    rcx = v7116;

    // 0x140aa200d: sub r9, rcx
    r9 = t117;

    // 0x140aa201a: add rdx, r9
    rdx = t118;

    // 0x140aa2021: sub r9, rdx
    r9 = v7128;

    // 0x140aa202e: add rsi, r9
    rsi = t119;

    // 0x140aa2031: imul rsi, r11
    rsi = v7160;

    // 0x140aa2035: add r15, r14
    r15 = t120;

    // 0x140aa2038: add r15, rax
    r15 = v7172;

    // 0x140aa203b: add r15, r10
    r15 = v7180;

    // 0x140aa203e: add r15, rcx
    r15 = t121;

    // 0x140aa2041: add r15, rdx
    r15 = v7196;

    // 0x140aa2044: add r15, rsi
    r15 = t122;

    // 0x140aa2051: add rax, r15
    rax = t123;

    // 0x140aa2054: add rax, qword ptr [rbp - 0x30]
    rax = t124;

    // 0x140aa205f: pop rbp
    rbp = v2057;

    // 0x1404871c0: mov rbp, qword ptr [r12 + 0x198]
    rbp = v7039;

    // 0x1418f786f: mov rax, qword ptr [r12]
    rax = v6342;

    // 0x1418f787d: add rcx, rax
    rcx = t125;

    // 0x1418f788e: add rdx, rax
    rdx = t126;

    // 0x1418f7899: add rcx, qword ptr [r12 + 0xc0]
    rcx = t127;

    // 0x1418f78ab: add rax, rcx
    rax = t128;

    // 0x141674d2f: mov rbp, rsp
    rbp = v7319;

    // 0x141674d39: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141674d41: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141674d50: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v6733;

    // 0x141674d58: mov r10, qword ptr [r12 + 0x198]
    r10 = v7280;

    // 0x141674d6a: xor rbx, r10
    rbx = t129;

    // 0x141674d7d: seta r15b
    r15 = t130;

    // 0x141674d8b: xor rsi, r10
    rsi = t131;

    // 0x141674d8e: sub rsi, rbx
    rsi = t132;

    // 0x141674d9b: add rdi, rsi
    rdi = t133;

    // 0x141674d9e: imul rdi, r15
    rdi = t134;

    // 0x141674db2: seta r8b
    r8 = t135;

    // 0x141674db6: mov r11, r8
    r11 = v7436;

    // 0x141674dc4: sub r8, rbx
    r8 = t136;

    // 0x141674dc7: sub r8, rdi
    r8 = t137;

    // 0x141674dca: sub r8, rcx
    r8 = t138;

    // 0x141674dd7: add rsi, r8
    rsi = t139;

    // 0x141674dda: imul rsi, r11
    rsi = t140;

    // 0x141674dde: add rbx, rcx
    rbx = t141;

    // 0x141674de1: add rbx, rdi
    rbx = t142;

    // 0x141674de4: add rbx, rsi
    rbx = t143;

    // 0x141674df1: xor rcx, r10
    rcx = t144;

    // 0x141674dfe: xor rsi, r10
    rsi = t145;

    // 0x141674e01: sub rsi, rcx
    rsi = t146;

    // 0x141674e0e: add rdi, rsi
    rdi = t147;

    // 0x141674e11: imul rdi, r15
    rdi = t148;

    // 0x141674e15: add rcx, rax
    rcx = t149;

    // 0x141674e22: add rax, rcx
    rax = t150;

    // 0x141674e25: add rax, rdi
    rax = t151;

    // 0x141674e39: setb sil
    rsi = t152;

    // 0x141674e4a: mov rax, r10
    rax = v7358;

    // 0x141674e51: seta r14b
    r14 = t153;

    // 0x141674e63: mov r10, rdx
    r10 = v7356;

    // 0x141674e66: xor r10, r8
    r10 = v7633;

    // 0x141674e6d: mov rcx, r10
    rcx = v7644;

    // 0x141674e74: mov rdi, r10
    rdi = v7644;

    // 0x141674e8f: mov r10, rdx
    r10 = v7356;

    // 0x141674e92: mov r9, rdx
    r9 = v7356;

    // 0x141674e95: xor r10, r8
    r10 = v7684;

    // 0x141674e9c: mov rcx, r10
    rcx = v7697;

    // 0x141674ea3: mov rdx, r10
    rdx = v7697;

    // 0x141674ec1: mov r10, r9
    r10 = v7688;

    // 0x141674ec4: xor r10, r8
    r10 = v7744;

    // 0x141674ecb: mov rcx, r10
    rcx = v7755;

    // 0x141674ed2: mov r11, r10
    r11 = v7755;

    // 0x141674f15: mov r10, r9
    r10 = v7688;

    // 0x141674f18: xor r10, r8
    r10 = v7840;

    // 0x141674f1f: mov rcx, r10
    rcx = v7851;

    // 0x141674f26: mov r11, r10
    r11 = v7851;

    // 0x141674f4a: mov ecx, eax
    rcx = t154;

    // 0x141674f4c: not cl
    rcx = t155;

    // 0x141674f60: or sil, cl
    rsi = t156;

    // 0x141674f63: movzx ecx, sil
    rcx = t157;

    // 0x141674f67: and ecx, 1
    rcx = t158;

    // 0x141674f6a: or rcx, rax
    rcx = v7956;

    // 0x141674f7e: imul rdi, rcx
    rdi = t159;

    // 0x141674f8c: mov r10, r9
    r10 = v7688;

    // 0x141674f8f: xor r10, r8
    r10 = v7987;

    // 0x141674f96: mov rcx, r10
    rcx = v7998;

    // 0x141674f9d: mov rsi, r10
    rsi = v7998;

    // 0x141674fb1: add rax, rdi
    rax = t160;

    // 0x141674fb4: mov r13, rax
    r13 = v8029;

    // 0x141674fc8: mov r8, r9
    r8 = v7688;

    // 0x141674fcb: xor r8, rdi
    r8 = v8050;

    // 0x141674fd2: mov rcx, r8
    rcx = v8061;

    // 0x141674fd9: mov rax, r8
    rax = v8061;

    // 0x141674fed: mov r11, r9
    r11 = v7688;

    // 0x141674ff0: xor r11, r10
    r11 = v8090;

    // 0x141674ff7: mov rcx, r11
    rcx = v8101;

    // 0x141674ffe: mov r14, r11
    r14 = v8101;

    // 0x141675034: mov r10, r9
    r10 = v7688;

    // 0x141675037: xor r10, rdi
    r10 = v8168;

    // 0x14167503e: mov rcx, r10
    rcx = v8190;

    // 0x141675045: mov r11, r10
    r11 = v8190;

    // 0x141675066: imul r13, qword ptr [r12 + 0x120]
    r13 = t161;

    // 0x14167509d: mov r10, r9
    r10 = v7688;

    // 0x1416750a0: xor r10, r8
    r10 = v8305;

    // 0x1416750a7: mov rcx, r10
    rcx = v8316;

    // 0x1416750ae: mov r11, r10
    r11 = v8316;

    // 0x1416750d4: mov rax, qword ptr [r12 + 0x88]
    rax = v6512;

    // 0x1416750e6: mov r10, rax
    r10 = v8382;

    // 0x1416750e9: xor r10, rsi
    r10 = t162;

    // 0x1416750ec: imul r10, rsi
    r10 = t163;

    // 0x1416750f0: mov rcx, r10
    rcx = v8395;

    // 0x1416750f3: shr rcx, 0x3c
    rcx = t164;

    // 0x1416750f7: mov r8, r10
    r8 = v8395;

    // 0x1416750fa: shr r8, 0x20
    r8 = t165;

    // 0x1416750fe: shr r8, cl
    r8 = t166;

    // 0x141675107: xor r8, r10
    r8 = t167;

    // 0x14167510a: imul r8, rsi
    r8 = t168;

    // 0x141675118: mov r10, rax
    r10 = v8382;

    // 0x14167511b: xor r10, rdi
    r10 = t169;

    // 0x14167511e: imul r10, rdi
    r10 = t170;

    // 0x141675122: mov rcx, r10
    rcx = v8464;

    // 0x141675125: shr rcx, 0x3c
    rcx = t171;

    // 0x141675129: mov rsi, r10
    rsi = v8464;

    // 0x14167512c: shr rsi, 0x20
    rsi = t172;

    // 0x141675130: shr rsi, cl
    rsi = t173;

    // 0x141675133: xor rsi, r10
    rsi = t174;

    // 0x141675136: imul rsi, rdi
    rsi = t175;

    // 0x14167513a: xor r8, rsi
    r8 = t176;

    // 0x141675147: xor rdi, r8
    rdi = t177;

    // 0x141675154: mov r11, rax
    r11 = v8382;

    // 0x141675157: xor r11, r10
    r11 = t178;

    // 0x14167515a: imul r11, r10
    r11 = t179;

    // 0x14167515e: mov rcx, r11
    rcx = v8531;

    // 0x141675161: shr rcx, 0x3c
    rcx = t180;

    // 0x141675165: mov r8, r11
    r8 = v8531;

    // 0x141675168: shr r8, 0x20
    r8 = t181;

    // 0x14167516c: shr r8, cl
    r8 = t182;

    // 0x14167516f: xor r8, r11
    r8 = t183;

    // 0x141675172: imul r8, r10
    r8 = t184;

    // 0x141675176: xor r8, rsi
    r8 = t185;

    // 0x141675183: mov r11, rax
    r11 = v8382;

    // 0x14167518d: xor r11, r10
    r11 = t186;

    // 0x141675190: imul r11, r10
    r11 = t187;

    // 0x141675194: mov rcx, r11
    rcx = v8600;

    // 0x141675197: shr rcx, 0x3c
    rcx = t188;

    // 0x14167519b: mov r14, r11
    r14 = v8600;

    // 0x14167519e: shr r14, 0x20
    r14 = t189;

    // 0x1416751a2: shr r14, cl
    r14 = t190;

    // 0x1416751af: xor rcx, r8
    rcx = t191;

    // 0x1416751b2: or rcx, rdi
    rcx = t192;

    // 0x1416751b5: xor r14, r11
    r14 = t193;

    // 0x1416751b8: imul r14, r10
    r14 = t194;

    // 0x1416751bc: xor r14, rsi
    r14 = t195;

    // 0x1416751c9: xor rdi, r14
    rdi = t196;

    // 0x1416751d0: mov r14, qword ptr [rbp - 0x28]
    r14 = v7358;

    // 0x1416751d4: mov edx, r14d
    rdx = t197;

    // 0x1416751d7: and edx, r15d
    rdx = t198;

    // 0x1416751e8: sub r10, r13
    r10 = v8700;

    // 0x1416751eb: imul r10, rdx
    r10 = t199;

    // 0x1416751f2: or rdi, rcx
    rdi = t200;

    // 0x1416751f5: sete r9b
    r9 = t201;

    // 0x141675203: xor rax, rdi
    rax = t202;

    // 0x141675206: imul rax, rdi
    rax = t203;

    // 0x14167520a: mov rcx, rax
    rcx = v8739;

    // 0x14167520d: shr rcx, 0x3c
    rcx = t204;

    // 0x141675211: mov r8, rax
    r8 = v8739;

    // 0x141675214: shr r8, 0x20
    r8 = t205;

    // 0x141675218: shr r8, cl
    r8 = t206;

    // 0x14167521b: mov rcx, qword ptr [r12]
    rcx = v7259;

    // 0x141675223: mov r11, qword ptr [r12 + 8]
    r11 = v6330;

    // 0x141675228: mov rcx, qword ptr [r12 + 0x100]
    rcx = v6788;

    // 0x141675237: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141675243: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141675253: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6824;

    // 0x141675269: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7573;

    // 0x141675271: and r9d, r15d
    r9 = t207;

    // 0x141675274: xor r8, rax
    r8 = t208;

    // 0x141675277: imul r8, rdi
    r8 = t209;

    // 0x14167527b: xor r8, rsi
    r8 = t210;

    // 0x14167527e: add r10, r13
    r10 = v8710;

    // 0x141675281: sub r8, r10
    r8 = t211;

    // 0x14167528e: add r15, r8
    r15 = t212;

    // 0x141675291: imul r15, r9
    r15 = t213;

    // 0x141675295: mov rbx, r9
    rbx = v8862;

    // 0x141675298: add r15, r10
    r15 = t214;

    // 0x1416752a5: mov r9, qword ptr [rbp - 0x58]
    r9 = v7688;

    // 0x1416752a9: mov rdx, r9
    rdx = v8929;

    // 0x1416752ac: xor rdx, rax
    rdx = v8927;

    // 0x1416752b3: mov rcx, rdx
    rcx = v8940;

    // 0x1416752ba: mov rsi, rdx
    rsi = v8940;

    // 0x1416752d1: mov r8, r9
    r8 = v8929;

    // 0x1416752d4: xor r8, rdi
    r8 = v8976;

    // 0x1416752db: mov rcx, r8
    rcx = v8987;

    // 0x1416752e2: mov rdx, r8
    rdx = v8987;

    // 0x141675304: mov rdi, r9
    rdi = v8929;

    // 0x141675307: xor rdi, rax
    rdi = v9038;

    // 0x14167530e: mov rcx, rdi
    rcx = v9049;

    // 0x141675315: mov r8, rdi
    r8 = v9049;

    // 0x141675343: mov r12, r14
    r12 = v8676;

    // 0x141675346: mov edi, r12d
    rdi = t215;

    // 0x141675349: mov r8, qword ptr [rbp - 0x10]
    r8 = v7436;

    // 0x14167534d: and dil, r8b
    rdi = t216;

    // 0x14167535a: sub rdx, r15
    rdx = t217;

    // 0x14167535d: movzx edi, dil
    rdi = t218;

    // 0x141675365: imul rdx, rdi
    rdx = t219;

    // 0x14167536c: sete dil
    rdi = t220;

    // 0x141675370: and dil, r8b
    rdi = t220;

    // 0x14167537d: mov r8, r9
    r8 = v8929;

    // 0x141675380: xor r8, rax
    r8 = v9173;

    // 0x141675387: mov rcx, r8
    rcx = v9184;

    // 0x14167538e: mov r10, r8
    r10 = v9184;

    // 0x1416753b4: mov r14, rcx
    r14 = v9248;

    // 0x1416753c1: mov r10, r9
    r10 = v8929;

    // 0x1416753c4: xor r10, r8
    r10 = v9252;

    // 0x1416753cb: mov rcx, r10
    rcx = v9263;

    // 0x1416753d2: mov rax, r10
    rax = v9263;

    // 0x1416753fb: mov r10, qword ptr [rbp - 0x98]
    r10 = v7963;

    // 0x141675402: imul rcx, r10
    rcx = t221;

    // 0x141675410: add rsi, rcx
    rsi = t222;

    // 0x14167541b: sub rax, r15
    rax = t223;

    // 0x14167541e: sub rax, rdx
    rax = t224;

    // 0x14167542b: xor r9, rsi
    r9 = v9379;

    // 0x141675432: mov rcx, r9
    rcx = v9388;

    // 0x141675439: mov r8, r9
    r8 = v9388;

    // 0x14167544d: add rcx, rax
    rcx = t225;

    // 0x14167545f: lea r9, [rdx + rcx]
    r9 = v9153;

    // 0x141675463: add r9, r15
    r9 = t226;

    // 0x141675466: sub r8, r15
    r8 = t227;

    // 0x141675469: sub r8, rdx
    r8 = t228;

    // 0x14167546c: sub r8, rcx
    r8 = v9467;

    // 0x14167546f: mov cl, byte ptr [rbp - 8]
    rcx = t229;

    // 0x141675472: and cl, r12b
    rcx = t230;

    // 0x14167547f: sub rax, r9
    rax = t231;

    // 0x141675482: movzx ecx, cl
    rcx = t232;

    // 0x141675489: imul rax, rcx
    rax = t233;

    // 0x14167548d: sub r8, rax
    r8 = t234;

    // 0x14167549a: add rcx, r8
    rcx = t235;

    // 0x14167549d: add r9, qword ptr [rbp - 0x38]
    r9 = t236;

    // 0x1416754a1: add r9, rax
    r9 = t237;

    // 0x1416754a4: mov r8, qword ptr [rbp - 0x48]
    r8 = v7926;

    // 0x1416754ac: add r9, rcx
    r9 = v9547;

    // 0x1416754b9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8424;

    // 0x1416754cb: add rsi, rdx
    rsi = v9577;

    // 0x1416754ce: mov rax, qword ptr [rbp - 0x70]
    rax = v8682;

    // 0x1416754d2: imul rsi, rax
    rsi = t238;

    // 0x1416754da: sub rdx, rsi
    rdx = t239;

    // 0x1416754e7: add r12, rdx
    r12 = t240;

    // 0x1416754ea: imul r12, rbx
    r12 = t241;

    // 0x1416754ee: or rbx, rax
    rbx = t242;

    // 0x1416754fb: imul rax, r10
    rax = t243;

    // 0x141675509: add rsi, rax
    rsi = t244;

    // 0x14167550c: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8796;

    // 0x141675510: sub r11, rdi
    r11 = t245;

    // 0x141675513: mov rax, rcx
    rax = v9571;

    // 0x14167551a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8809;

    // 0x14167551e: imul rsi, rcx
    rsi = t246;

    // 0x141675522: sub rcx, rdi
    rcx = t247;

    // 0x141675525: lea r15, [rax + rdi]
    r15 = v9649;

    // 0x141675529: sub rcx, rax
    rcx = v9671;

    // 0x14167552c: sub r11, rax
    r11 = v9651;

    // 0x14167552f: imul rcx, rbx
    rcx = t248;

    // 0x141675533: add r15, rcx
    r15 = t249;

    // 0x141675536: sub r11, rcx
    r11 = t250;

    // 0x141675547: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9140;

    // 0x14167554b: imul rdi, rcx
    rdi = t251;

    // 0x14167554f: sub rdx, r12
    rdx = t252;

    // 0x14167555c: add r14, rdx
    r14 = t253;

    // 0x14167555f: imul r14, rcx
    r14 = t254;

    // 0x141675563: or rcx, qword ptr [rbp - 8]
    rcx = t255;

    // 0x141675567: or rcx, qword ptr [rbp - 0x10]
    rcx = v9755;

    // 0x14167556b: or rcx, r8
    rcx = v9762;

    // 0x14167556e: imul r11, rcx
    r11 = t256;

    // 0x141675572: add r11, r15
    r11 = t257;

    // 0x14167557f: add r9, r15
    r9 = t258;

    // 0x141675582: add r9, 0x43a6f
    r9 = t259;

    // 0x141675589: mov rax, qword ptr [rbp - 0x78]
    rax = v6843;

    // 0x14167559e: imul r11, r10
    r11 = t260;

    // 0x1416755ac: add r13, r11
    r13 = t261;

    // 0x1416755af: imul r13, qword ptr [rbp - 0x90]
    r13 = t262;

    // 0x1416755be: mov r8, qword ptr [rbp - 0x50]
    r8 = v9348;

    // 0x1416755c9: mov r10, qword ptr [rbp - 0xa0]
    r10 = v8246;

    // 0x1416755de: mov r13, rax
    r13 = v9806;

    // 0x1416755eb: xor rsi, qword ptr [rbp - 0x28]
    rsi = t263;

    // 0x1416755ef: mov r10, qword ptr [rbp - 0x30]
    r10 = v8424;

    // 0x1416755f7: mov rax, qword ptr [rbp - 0x80]
    rax = v8833;

    // 0x1416755fb: mov r8, qword ptr [rbp - 0x88]
    r8 = v8783;

    // 0x141675602: sub rax, r8
    rax = t264;

    // 0x141675609: sub rsi, r8
    rsi = t265;

    // 0x14167560c: sub rsi, r10
    rsi = v9931;

    // 0x141675619: add r11, rsi
    r11 = t266;

    // 0x14167561c: imul r11, rbx
    r11 = t267;

    // 0x141675620: lea rsi, [r10 + r8]
    rsi = v9917;

    // 0x141675624: sub rax, r10
    rax = v9919;

    // 0x141675627: add rsi, r11
    rsi = t268;

    // 0x14167562a: sub rax, r11
    rax = t269;

    // 0x14167562d: imul rax, rcx
    rax = t270;

    // 0x141675631: add rax, rsi
    rax = t271;

    // 0x14167563b: add rdi, qword ptr [rbp - 0x40]
    rdi = t272;

    // 0x141675649: sub rax, rdi
    rax = t273;

    // 0x14167564c: add rdi, qword ptr [rbp - 0x38]
    rdi = t274;

    // 0x14167565a: add rsi, rdi
    rsi = t275;

    // 0x14167565d: mov rdi, qword ptr [rbp - 8]
    rdi = v9504;

    // 0x141675661: imul rax, rdi
    rax = t276;

    // 0x141675665: add rsi, rax
    rsi = t277;

    // 0x14167566f: sub rdx, r14
    rdx = t278;

    // 0x14167567c: lea rcx, [rdx + rax]
    rcx = t279;

    // 0x141675685: sub rdx, rcx
    rdx = v10071;

    // 0x141675692: add rsi, rdx
    rsi = t280;

    // 0x141675695: imul rsi, rdi
    rsi = t281;

    // 0x141675699: sub rdx, rsi
    rdx = t282;

    // 0x14167569c: add rdx, rax
    rdx = t283;

    // 0x1416756a4: add r15, qword ptr [rbp - 0xa8]
    r15 = v7343;

    // 0x1416756ab: add r15, qword ptr [rbp - 0x20]
    r15 = t284;

    // 0x1416756af: add r15, r12
    r15 = t285;

    // 0x1416756b2: add r15, r14
    r15 = t286;

    // 0x1416756b5: add r15, rcx
    r15 = v10153;

    // 0x1416756b8: add r15, rsi
    r15 = t287;

    // 0x1416756bb: add r15, rdx
    r15 = v10169;

    // 0x1416756c8: add rax, r15
    rax = t288;

    // 0x1416756cb: add rax, r9
    rax = t289;

    // 0x1416756ce: mov r12, r13
    r12 = v9898;

    // 0x1416756d8: pop rbp
    rbp = v7250;

    // 0x1416f43b8: mov rbp, rsp
    rbp = v10218;

    // 0x1416f43c2: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1416f43ce: mov r13, qword ptr [r12 + 0xf0]
    r13 = v9861;

    // 0x1416f43d6: mov r15, qword ptr [r12 + 0x198]
    r15 = v10052;

    // 0x1416f43e8: xor rcx, r15
    rcx = t290;

    // 0x1416f43f8: seta r10b
    r10 = t291;

    // 0x1416f440b: seta al
    rax = t292;

    // 0x1416f4420: setb dl
    rdx = t293;

    // 0x1416f4427: or dl, r10b
    rdx = t294;

    // 0x1416f442a: movzx edx, dl
    rdx = t295;

    // 0x1416f442d: add rcx, qword ptr [r12 + 0xa8]
    rcx = t296;

    // 0x1416f443c: sub rdi, rcx
    rdi = t297;

    // 0x1416f4449: add rsi, rdi
    rsi = t298;

    // 0x1416f444c: imul rsi, rdx
    rsi = t299;

    // 0x1416f4450: add rsi, rcx
    rsi = t300;

    // 0x1416f445d: xor rcx, r15
    rcx = t301;

    // 0x1416f446d: add rdx, rcx
    rdx = t302;

    // 0x1416f447e: mov r8, r13
    r8 = v10253;

    // 0x1416f4481: xor r8, rdx
    r8 = v10411;

    // 0x1416f4488: mov rcx, r8
    rcx = v10422;

    // 0x1416f448f: mov rdi, r8
    rdi = v10422;

    // 0x1416f44a6: mov r9, r13
    r9 = v10253;

    // 0x1416f44a9: xor r9, r8
    r9 = v10458;

    // 0x1416f44b0: mov rcx, r9
    rcx = v10469;

    // 0x1416f44b7: mov r11, r9
    r11 = v10469;

    // 0x1416f44cc: mov rbx, r11
    rbx = v10509;

    // 0x1416f44d9: mov r8, r13
    r8 = v10253;

    // 0x1416f44dc: xor r8, rdx
    r8 = v10515;

    // 0x1416f44e3: mov rcx, r8
    rcx = v10526;

    // 0x1416f44ea: mov r9, r8
    r9 = v10526;

    // 0x1416f44f1: shr r9, cl
    r9 = v10541;

    // 0x1416f4515: mov r9, r13
    r9 = v10253;

    // 0x1416f4518: xor r9, rdx
    r9 = v10582;

    // 0x1416f451f: mov rcx, r9
    rcx = v10593;

    // 0x1416f4526: mov r11, r9
    r11 = v10593;

    // 0x1416f456d: mov r9, r13
    r9 = v10253;

    // 0x1416f4570: xor r9, r8
    r9 = v10693;

    // 0x1416f4577: mov rcx, r9
    rcx = v10704;

    // 0x1416f457e: mov r11, r9
    r11 = v10704;

    // 0x1416f45a9: mov r14, rcx
    r14 = v10765;

    // 0x1416f45ba: mov r9, r13
    r9 = v10253;

    // 0x1416f45bd: xor r9, r8
    r9 = v10785;

    // 0x1416f45c4: mov rcx, r9
    rcx = v10796;

    // 0x1416f45cb: mov rdi, r9
    rdi = v10796;

    // 0x1416f45e2: mov rbx, r13
    rbx = v10253;

    // 0x1416f45e5: xor rbx, r11
    rbx = v10832;

    // 0x1416f45ec: mov rcx, rbx
    rcx = v10843;

    // 0x1416f45f3: mov r9, rbx
    r9 = v10843;

    // 0x1416f4615: mov r11, r13
    r11 = v10253;

    // 0x1416f4618: xor r11, r8
    r11 = v10894;

    // 0x1416f461f: mov rcx, r11
    rcx = v10905;

    // 0x1416f4626: mov rbx, r11
    rbx = v10905;

    // 0x1416f4658: mov r11d, r15d
    r11 = t303;

    // 0x1416f465b: and r11d, eax
    r11 = t304;

    // 0x1416f466c: sub r8, rdx
    r8 = v10996;

    // 0x1416f466f: imul r8, r11
    r8 = t305;

    // 0x1416f4683: mov r11, r13
    r11 = v10253;

    // 0x1416f4686: xor r11, r9
    r11 = v11019;

    // 0x1416f468d: mov rcx, r11
    rcx = v11030;

    // 0x1416f4694: mov r14, r11
    r14 = v11030;

    // 0x1416f46be: mov rbx, r9
    rbx = v11101;

    // 0x1416f46ce: mov r11, r13
    r11 = v10253;

    // 0x1416f46d1: xor r11, r9
    r11 = v11107;

    // 0x1416f46d8: mov rcx, r11
    rcx = v11118;

    // 0x1416f46df: mov r14, r11
    r14 = v11118;

    // 0x1416f46fd: add r8, rdx
    r8 = v11006;

    // 0x1416f4700: mov rax, r14
    rax = v11176;

    // 0x1416f4703: sub rax, r8
    rax = t306;

    // 0x1416f4710: add r11, rax
    r11 = t307;

    // 0x1416f4717: add r11, r8
    r11 = v11194;

    // 0x1416f471a: mov rax, qword ptr [r12 + 0x170]
    rax = v9991;

    // 0x1416f472c: mov r8, rax
    r8 = v11234;

    // 0x1416f472f: xor r8, rdi
    r8 = t308;

    // 0x1416f4732: imul r8, rdi
    r8 = t309;

    // 0x1416f4736: mov rcx, r8
    rcx = v11247;

    // 0x1416f4739: shr rcx, 0x3c
    rcx = t310;

    // 0x1416f473d: mov rdx, r8
    rdx = v11247;

    // 0x1416f4740: shr rdx, 0x20
    rdx = t311;

    // 0x1416f4744: shr rdx, cl
    rdx = t312;

    // 0x1416f4751: mov r14, rax
    r14 = v11234;

    // 0x1416f4754: xor r14, rbx
    r14 = t313;

    // 0x1416f4757: imul r14, rbx
    r14 = t314;

    // 0x1416f475b: mov rcx, r14
    rcx = v11287;

    // 0x1416f475e: shr rcx, 0x3c
    rcx = t315;

    // 0x1416f4762: mov r9, r14
    r9 = v11287;

    // 0x1416f4765: shr r9, 0x20
    r9 = t316;

    // 0x1416f4769: shr r9, cl
    r9 = t317;

    // 0x1416f476c: xor rdx, r8
    rdx = t318;

    // 0x1416f476f: imul rdx, rdi
    rdx = t319;

    // 0x1416f4773: xor r9, r14
    r9 = t320;

    // 0x1416f4776: imul r9, rbx
    r9 = t321;

    // 0x1416f477a: xor rdx, r9
    rdx = t322;

    // 0x1416f4787: xor rdi, rdx
    rdi = t323;

    // 0x1416f4794: mov r8, rax
    r8 = v11234;

    // 0x1416f4797: xor r8, rdx
    r8 = t324;

    // 0x1416f479a: imul r8, rdx
    r8 = t325;

    // 0x1416f479e: mov rcx, r8
    rcx = v11365;

    // 0x1416f47a1: shr rcx, 0x3c
    rcx = t326;

    // 0x1416f47a5: mov rbx, r8
    rbx = v11365;

    // 0x1416f47a8: shr rbx, 0x20
    rbx = t327;

    // 0x1416f47ac: shr rbx, cl
    rbx = t328;

    // 0x1416f47af: xor rbx, r8
    rbx = t329;

    // 0x1416f47b2: imul rbx, rdx
    rbx = t330;

    // 0x1416f47b6: xor rbx, r9
    rbx = t331;

    // 0x1416f47c3: xor rcx, rbx
    rcx = t332;

    // 0x1416f47c6: mov edx, r15d
    rdx = t333;

    // 0x1416f47c9: and dl, r10b
    rdx = t334;

    // 0x1416f47d6: sub r14, r11
    r14 = t335;

    // 0x1416f47d9: movzx edx, dl
    rdx = t336;

    // 0x1416f47e0: imul r14, rdx
    r14 = t337;

    // 0x1416f47e4: or rcx, rdi
    rcx = t338;

    // 0x1416f47e7: sete dl
    rdx = t339;

    // 0x1416f47f4: mov r8, rax
    r8 = v11234;

    // 0x1416f47f7: xor r8, rdi
    r8 = t340;

    // 0x1416f47fa: imul r8, rdi
    r8 = t341;

    // 0x1416f47fe: mov rcx, r8
    rcx = v11480;

    // 0x1416f4801: shr rcx, 0x3c
    rcx = t342;

    // 0x1416f4805: mov rbx, r8
    rbx = v11480;

    // 0x1416f4808: shr rbx, 0x20
    rbx = t343;

    // 0x1416f480c: shr rbx, cl
    rbx = t344;

    // 0x1416f480f: xor rbx, r8
    rbx = t345;

    // 0x1416f4812: imul rbx, rdi
    rbx = t346;

    // 0x1416f4816: and dl, r10b
    rdx = t347;

    // 0x1416f4819: xor rbx, r9
    rbx = t348;

    // 0x1416f482e: sete dil
    rdi = t349;

    // 0x1416f4832: movzx ecx, dl
    rcx = t350;

    // 0x1416f4835: and edi, ecx
    rdi = t351;

    // 0x1416f4837: mov r10, rdi
    r10 = v11553;

    // 0x1416f4848: xor rax, rdx
    rax = t352;

    // 0x1416f484b: imul rax, rdx
    rax = t353;

    // 0x1416f484f: mov rcx, rax
    rcx = v11582;

    // 0x1416f4852: shr rcx, 0x3c
    rcx = t354;

    // 0x1416f4856: mov r8, rax
    r8 = v11582;

    // 0x1416f4859: shr r8, 0x20
    r8 = t355;

    // 0x1416f485d: shr r8, cl
    r8 = t356;

    // 0x1416f4860: xor r8, rax
    r8 = t357;

    // 0x1416f4863: imul r8, rdx
    r8 = t358;

    // 0x1416f4867: xor r8, r9
    r8 = t359;

    // 0x1416f486a: mov rax, r8
    rax = v11622;

    // 0x1416f486d: sub rax, r11
    rax = t360;

    // 0x1416f4870: sub rax, r14
    rax = t361;

    // 0x1416f487d: add rdi, rax
    rdi = t362;

    // 0x1416f4880: imul rdi, r10
    rdi = t363;

    // 0x1416f4895: seta r9b
    r9 = t364;

    // 0x1416f48a3: mov rbx, r13
    rbx = v10253;

    // 0x1416f48a6: xor rbx, rax
    rbx = v11684;

    // 0x1416f48ad: mov rcx, rbx
    rcx = v11695;

    // 0x1416f48b4: mov rdx, rbx
    rdx = v11695;

    // 0x1416f48be: mov rcx, qword ptr [r12]
    rcx = v9798;

    // 0x1416f48c6: mov rcx, qword ptr [r12 + 8]
    rcx = v9780;

    // 0x1416f48cf: mov rcx, qword ptr [r12 + 0x100]
    rcx = v6788;

    // 0x1416f48e5: mov r10, qword ptr [rbp - 8]
    r10 = v10392;

    // 0x1416f48fe: mov rbx, r13
    rbx = v10253;

    // 0x1416f4901: xor rbx, rsi
    rbx = v11789;

    // 0x1416f4908: mov rcx, rbx
    rcx = v11800;

    // 0x1416f490f: mov rax, rbx
    rax = v11800;

    // 0x1416f493a: mov r10, r13
    r10 = v10253;

    // 0x1416f493d: xor r10, rdx
    r10 = v11856;

    // 0x1416f4944: mov rcx, r10
    rcx = v11867;

    // 0x1416f494b: mov rsi, r10
    rsi = v11867;

    // 0x1416f496c: mov r10d, r15d
    r10 = t365;

    // 0x1416f496f: and r10b, r9b
    r10 = t366;

    // 0x1416f4972: lea rdx, [r14 + rdi]
    rdx = t367;

    // 0x1416f4976: add rdx, r11
    rdx = t368;

    // 0x1416f4983: sub rsi, rdx
    rsi = t369;

    // 0x1416f4986: movzx r10d, r10b
    r10 = t370;

    // 0x1416f498e: imul rsi, r10
    rsi = t371;

    // 0x1416f4995: sete r10b
    r10 = t372;

    // 0x1416f49a7: mov r12, r13
    r12 = v10253;

    // 0x1416f49aa: xor r12, rbx
    r12 = v11981;

    // 0x1416f49b1: mov rcx, r12
    rcx = v12003;

    // 0x1416f49b8: mov r15, r12
    r15 = v12003;

    // 0x1416f49c9: and r10b, r9b
    r10 = t372;

    // 0x1416f49f1: xor r13, r10
    r13 = v12085;

    // 0x1416f49f8: mov rcx, r13
    rcx = v12094;

    // 0x1416f49ff: mov r9, r13
    r9 = v12094;

    // 0x1416f4a13: mov rax, r9
    rax = v12134;

    // 0x1416f4a16: sub rax, r11
    rax = t373;

    // 0x1416f4a19: sub rax, r14
    rax = t374;

    // 0x1416f4a1c: sub rax, rdi
    rax = t375;

    // 0x1416f4a1f: sub rax, rsi
    rax = t376;

    // 0x1416f4a2c: add rdi, rax
    rdi = t377;

    // 0x1416f4a2f: add rdx, qword ptr [rbp - 0x10]
    rdx = t378;

    // 0x1416f4a33: add rdx, rsi
    rdx = t379;

    // 0x1416f4a40: add r13, rdx
    r13 = t380;

    // 0x1416f4a47: add r13, rdi
    r13 = v12203;

    // 0x1416f4a58: mov rax, qword ptr [rbp - 0x28]
    rax = v10255;

    // 0x1416f4a5c: xor rdx, rax
    rdx = t381;

    // 0x1416f4a5f: not al
    rax = t382;

    // 0x1416f4a61: movzx eax, al
    rax = t383;

    // 0x1416f4a64: and eax, 1
    rax = t384;

    // 0x1416f4a67: or rax, qword ptr [rbp - 0x78]
    rax = t385;

    // 0x1416f4a75: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11737;

    // 0x1416f4a79: imul rsi, rdi
    rsi = t386;

    // 0x1416f4a7d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11750;

    // 0x1416f4a81: sub rdi, rcx
    rdi = t387;

    // 0x1416f4a84: mov r15, qword ptr [rbp - 0x50]
    r15 = v11443;

    // 0x1416f4a88: mov r11, qword ptr [rbp - 0x48]
    r11 = v11553;

    // 0x1416f4a8c: or r15, r11
    r15 = t388;

    // 0x1416f4a8f: mov r14, qword ptr [rbp - 0x18]
    r14 = v11147;

    // 0x1416f4a93: or rax, r14
    rax = v12259;

    // 0x1416f4a96: or rax, r15
    rax = t389;

    // 0x1416f4a99: imul rax, rdi
    rax = t390;

    // 0x1416f4a9d: sub rsi, rcx
    rsi = t391;

    // 0x1416f4aa0: lea r10, [rax + rcx]
    r10 = t392;

    // 0x1416f4aa4: sub rsi, rax
    rsi = t393;

    // 0x1416f4aa7: sub rdi, rax
    rdi = t394;

    // 0x1416f4aaa: mov rcx, qword ptr [rbp - 8]
    rcx = v11955;

    // 0x1416f4aae: imul rsi, rcx
    rsi = t395;

    // 0x1416f4ab2: add r10, rsi
    r10 = t396;

    // 0x1416f4ab5: sub rdi, rsi
    rdi = t397;

    // 0x1416f4abc: add rdi, r10
    rdi = v12347;

    // 0x1416f4abf: mov r12, qword ptr [rbp - 0x30]
    r12 = v10203;

    // 0x1416f4ada: mov r10, qword ptr [rbp - 0x60]
    r10 = v10765;

    // 0x1416f4ae2: mov rdi, qword ptr [rbp - 0x58]
    rdi = v11176;

    // 0x1416f4ae6: sub rdi, rsi
    rdi = v12415;

    // 0x1416f4afa: add rax, rsi
    rax = v12411;

    // 0x1416f4b07: add rsi, rdx
    rsi = t398;

    // 0x1416f4b0a: mov rdx, rax
    rdx = v12439;

    // 0x1416f4b10: mov rdi, rdx
    rdi = v12459;

    // 0x1416f4b13: mov r13, qword ptr [rbp - 0x10]
    r13 = v11724;

    // 0x1416f4b17: sub rdi, r13
    rdi = t399;

    // 0x1416f4b1a: add rsi, rdi
    rsi = t400;

    // 0x1416f4b1d: imul rsi, r15
    rsi = t401;

    // 0x1416f4b21: sub rdx, rsi
    rdx = t402;

    // 0x1416f4b2e: add rdi, rdx
    rdi = t403;

    // 0x1416f4b31: imul rdi, rcx
    rdi = t404;

    // 0x1416f4b35: sub r9, rax
    r9 = v12134;

    // 0x1416f4b38: sub r9, rsi
    r9 = t405;

    // 0x1416f4b3b: sub r9, rdi
    r9 = t406;

    // 0x1416f4b48: add rdx, r9
    rdx = t407;

    // 0x1416f4b4b: add rax, r13
    rax = v12469;

    // 0x1416f4b4e: add rax, rsi
    rax = t408;

    // 0x1416f4b51: add rax, rdi
    rax = t409;

    // 0x1416f4b5e: add rsi, rax
    rsi = t410;

    // 0x1416f4b65: add rsi, rdx
    rsi = v12573;

    // 0x1416f4b7a: add rax, r8
    rax = t411;

    // 0x1416f4b7d: imul rax, r11
    rax = t412;

    // 0x1416f4b81: mov r11, qword ptr [rbp - 0x80]
    r11 = v10240;

    // 0x1416f4b85: mov rsi, r13
    rsi = v12469;

    // 0x1416f4b88: add rsi, r11
    rsi = t413;

    // 0x1416f4b95: add rdx, rsi
    rdx = t414;

    // 0x1416f4b98: add rdx, rax
    rdx = t415;

    // 0x1416f4bc9: add rdx, rsi
    rdx = v12671;

    // 0x1416f4bcc: imul rdx, qword ptr [rbp - 0x68]
    rdx = t416;

    // 0x1416f4bd1: sub rsi, rdx
    rsi = t417;

    // 0x1416f4bde: add rdi, rsi
    rdi = t418;

    // 0x1416f4be6: sub rsi, rdi
    rsi = v12685;

    // 0x1416f4bf3: add r8, rsi
    r8 = t419;

    // 0x1416f4bf6: imul r8, r15
    r8 = t420;

    // 0x1416f4bfa: sub rsi, r8
    rsi = t421;

    // 0x1416f4c07: add r9, rsi
    r9 = t422;

    // 0x1416f4c0a: imul r9, rcx
    r9 = t423;

    // 0x1416f4c0e: sub rsi, r9
    rsi = t424;

    // 0x1416f4c1b: add r10, rsi
    r10 = t425;

    // 0x1416f4c22: add rax, r11
    rax = v12618;

    // 0x1416f4c25: add rax, rdx
    rax = t426;

    // 0x1416f4c28: add rax, rdi
    rax = v12781;

    // 0x1416f4c2b: add rax, r8
    rax = t427;

    // 0x1416f4c2e: add rax, r9
    rax = t428;

    // 0x1416f4c31: add rax, r10
    rax = v12805;

    // 0x1416f4c3e: add rdx, rax
    rdx = t429;

    // 0x1416f4c41: add rdx, qword ptr [rbp - 0x20]
    rdx = t430;

    // 0x1416f4c4c: pop rbp
    rbp = v10213;

    // 0x1403edd0c: mov rsp, r12
    rsp = v12375;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12367;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6459;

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
    rsi = v9846;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6565;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9861;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6788;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6807;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9874;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9667;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9991;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d2f8: pop rax
    rax = v12897;

    // 0x14038d313: pop rax
    rax = v13165;

    // 0x14038d3d5: pop rbx
    rbx = v12915;

    // 0x14038d3d6: pop rax
    rax = v13212;

    // 0x14267f63f: mov rax, qword ptr [r12 + 0xb8]
    rax = v13274;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v13590;

    // 0x14038efcd: mov rsp, r12
    rsp = v13557;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t431;
    zmm0 = t432;
    zmm0 = t433;
    zmm0 = t434;
    zmm0 = t435;
    zmm0 = t436;
    zmm0 = t437;
    zmm0 = t438;
    zmm0 = t439;
    zmm0 = t440;
    zmm0 = 0x0;

    // 0x14038effb: add rdi, 0x10
    rdi = 0x190;

    // 0x14038f004: mov r12, rsp
    r12 = v13630;

    // 0x14038f00b: sub rsp, 8
    rsp = 0x7fff001fedf8;

    // 0x1417a450b: mov rdx, qword ptr [r12 + 0x118]
    rdx = v12907;

    // 0x1417a4517: lea rdx, [rax - 0x10]
    rdx = 0x7fff001fefe8;

    // 0x1417a453e: lea rax, [rcx + 0x42211c]
    rax = 0x140425edf;

    // 0x1417a454d: add rcx, 0x3ff830
    rcx = 0x1404035f3;

    // 0x1404035f3: mov rbp, qword ptr [r12 + 0x190]
    rbp = v14695;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t441;
    *(uint8_t*)0x7fff001fee4e = t442;
    *(uint8_t*)0x7fff001fee4d = t443;
    *(uint8_t*)0x7fff001fee4c = t444;
    *(uint8_t*)0x7fff001fee4b = t445;
    *(uint8_t*)0x7fff001fee4a = t446;
    *(uint8_t*)0x7fff001fee49 = t447;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t448;
    *(uint8_t*)0x7fff001fee76 = t449;
    *(uint8_t*)0x7fff001fee75 = t450;
    *(uint8_t*)0x7fff001fee74 = t451;
    *(uint8_t*)0x7fff001fee73 = t452;
    *(uint8_t*)0x7fff001fee72 = t453;
    *(uint8_t*)0x7fff001fee71 = t454;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t455;
    *(uint8_t*)0x7fff001fee96 = t456;
    *(uint8_t*)0x7fff001fee95 = t457;
    *(uint8_t*)0x7fff001fee94 = t458;
    *(uint8_t*)0x7fff001fee93 = t459;
    *(uint8_t*)0x7fff001fee92 = t460;
    *(uint8_t*)0x7fff001fee91 = t461;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t462;
    *(uint8_t*)0x7fff001feece = t463;
    *(uint8_t*)0x7fff001feecd = t464;
    *(uint8_t*)0x7fff001feecc = t465;
    *(uint8_t*)0x7fff001feecb = t466;
    *(uint8_t*)0x7fff001feeca = t467;
    *(uint8_t*)0x7fff001feec9 = t468;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t469;
    *(uint8_t*)0x7fff001fee26 = t470;
    *(uint8_t*)0x7fff001fee25 = t471;
    *(uint8_t*)0x7fff001fee24 = t472;
    *(uint8_t*)0x7fff001fee23 = t473;
    *(uint8_t*)0x7fff001fee22 = t474;
    *(uint8_t*)0x7fff001fee21 = t475;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t476;
    *(uint8_t*)0x7fff001fef2e = t477;
    *(uint8_t*)0x7fff001fef2d = t478;
    *(uint8_t*)0x7fff001fef2c = t479;
    *(uint8_t*)0x7fff001fef2b = t480;
    *(uint8_t*)0x7fff001fef2a = t481;
    *(uint8_t*)0x7fff001fef29 = t482;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t483;
    *(uint8_t*)0x7fff001fef3e = t484;
    *(uint8_t*)0x7fff001fef3d = t485;
    *(uint8_t*)0x7fff001fef3c = t486;
    *(uint8_t*)0x7fff001fef3b = t487;
    *(uint8_t*)0x7fff001fef3a = t488;
    *(uint8_t*)0x7fff001fef39 = t489;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t490;
    *(uint8_t*)0x7fff001fef46 = t491;
    *(uint8_t*)0x7fff001fef45 = t492;
    *(uint8_t*)0x7fff001fef44 = t493;
    *(uint8_t*)0x7fff001fef43 = t494;
    *(uint8_t*)0x7fff001fef42 = t495;
    *(uint8_t*)0x7fff001fef41 = t496;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t497;
    *(uint8_t*)0x7fff001fef66 = t498;
    *(uint8_t*)0x7fff001fef65 = t499;
    *(uint8_t*)0x7fff001fef64 = t500;
    *(uint8_t*)0x7fff001fef63 = t501;
    *(uint8_t*)0x7fff001fef62 = t502;
    *(uint8_t*)0x7fff001fef61 = t503;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t504;
    *(uint8_t*)0x7fff001fef96 = t505;
    *(uint8_t*)0x7fff001fef95 = t506;
    *(uint8_t*)0x7fff001fef94 = t507;
    *(uint8_t*)0x7fff001fef93 = t508;
    *(uint8_t*)0x7fff001fef92 = t509;
    *(uint8_t*)0x7fff001fef91 = t510;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t511;
    *(uint8_t*)0x7fff001fef9e = t512;
    *(uint8_t*)0x7fff001fef9d = t513;
    *(uint8_t*)0x7fff001fef9c = t514;
    *(uint8_t*)0x7fff001fef9b = t515;
    *(uint8_t*)0x7fff001fef9a = t516;
    *(uint8_t*)0x7fff001fef99 = t517;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t518;
    *(uint8_t*)0x7fff001fefb6 = t519;
    *(uint8_t*)0x7fff001fefb5 = t520;
    *(uint8_t*)0x7fff001fefb4 = t521;
    *(uint8_t*)0x7fff001fefb3 = t522;
    *(uint8_t*)0x7fff001fefb2 = t523;
    *(uint8_t*)0x7fff001fefb1 = t524;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403edd37: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14230fdb1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14230fdc2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140aa118f: push rbp
    *(uint8_t*)0x7fff001fee37 = t497;
    *(uint8_t*)0x7fff001fee36 = t498;
    *(uint8_t*)0x7fff001fee35 = t499;
    *(uint8_t*)0x7fff001fee34 = t500;
    *(uint8_t*)0x7fff001fee33 = t501;
    *(uint8_t*)0x7fff001fee32 = t502;
    *(uint8_t*)0x7fff001fee31 = t503;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140aa11a2: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x140aa11cd: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x49957ca6277bf457;

    // 0x140aa11e0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x49957ca6277bf458;

    // 0x140aa11e9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2849;

    // 0x140aa123e: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2937;

    // 0x140aa1251: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfcc5014f54931d9;

    // 0x140aa1257: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2972;

    // 0x140aa1265: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfcc5014f54931da;

    // 0x140aa12d9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3119;

    // 0x140aa130f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3108;

    // 0x140aa1322: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3217;

    // 0x140aa1336: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x140aa1348: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140aa1372: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe29f17fa20130614;

    // 0x140aa1378: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3341;

    // 0x140aa13ec: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3362;

    // 0x140aa141c: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0xa9;
    *(uint8_t*)0x7fff001fed5e = 0xf9;
    *(uint8_t*)0x7fff001fed5d = 0x8b;
    *(uint8_t*)0x7fff001fed5c = 0xa8;
    *(uint8_t*)0x7fff001fed5b = 0x91;
    *(uint8_t*)0x7fff001fed5a = 0x1d;
    *(uint8_t*)0x7fff001fed59 = 0x79;
    *(uint64_t*)0x7fff001fed58 = v3407;

    // 0x140aa1479: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa1489: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3657;

    // 0x140aa14c7: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3721;

    // 0x140aa14d1: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3736;

    // 0x140aa14dc: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t525;
    *(uint8_t*)0x7fff001fed4e = t526;
    *(uint8_t*)0x7fff001fed4d = t527;
    *(uint8_t*)0x7fff001fed4c = t528;
    *(uint8_t*)0x7fff001fed4b = t529;
    *(uint8_t*)0x7fff001fed4a = t530;
    *(uint8_t*)0x7fff001fed49 = t531;
    *(uint64_t*)0x7fff001fed48 = v3749;

    // 0x140aa14e7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t532;
    *(uint8_t*)0x7fff001fee26 = t533;
    *(uint8_t*)0x7fff001fee25 = t534;
    *(uint8_t*)0x7fff001fee24 = t535;
    *(uint8_t*)0x7fff001fee23 = t536;
    *(uint8_t*)0x7fff001fee22 = t537;
    *(uint8_t*)0x7fff001fee21 = t538;
    *(uint64_t*)0x7fff001fee20 = v3762;

    // 0x140aa14f2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t539;
    *(uint8_t*)0x7fff001fed36 = t540;
    *(uint8_t*)0x7fff001fed35 = t541;
    *(uint8_t*)0x7fff001fed34 = t542;
    *(uint8_t*)0x7fff001fed33 = t543;
    *(uint8_t*)0x7fff001fed32 = t544;
    *(uint8_t*)0x7fff001fed31 = t545;
    *(uint64_t*)0x7fff001fed30 = v3775;

    // 0x140aa1507: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t546;
    *(uint8_t*)0x7fff001fed2e = t547;
    *(uint8_t*)0x7fff001fed2d = t548;
    *(uint8_t*)0x7fff001fed2c = t549;
    *(uint8_t*)0x7fff001fed2b = t550;
    *(uint8_t*)0x7fff001fed2a = t551;
    *(uint8_t*)0x7fff001fed29 = t552;
    *(uint64_t*)0x7fff001fed28 = v3790;

    // 0x140aa1515: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t553;
    *(uint8_t*)0x7fff001fedd6 = t554;
    *(uint8_t*)0x7fff001fedd5 = t555;
    *(uint8_t*)0x7fff001fedd4 = t556;
    *(uint8_t*)0x7fff001fedd3 = t557;
    *(uint8_t*)0x7fff001fedd2 = t558;
    *(uint8_t*)0x7fff001fedd1 = t559;
    *(uint64_t*)0x7fff001fedd0 = v3803;

    // 0x140aa1520: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t560;
    *(uint8_t*)0x7fff001fed26 = t561;
    *(uint8_t*)0x7fff001fed25 = t562;
    *(uint8_t*)0x7fff001fed24 = t563;
    *(uint8_t*)0x7fff001fed23 = t564;
    *(uint8_t*)0x7fff001fed22 = t565;
    *(uint8_t*)0x7fff001fed21 = t566;
    *(uint64_t*)0x7fff001fed20 = v3816;

    // 0x140aa1538: mov qword ptr [rax + r9], r11
    *(uint64_t*)0x7fff001fed10 = v2927;

    // 0x140aa158c: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed10 = v3901;

    // 0x140aa1593: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x5e;
    *(uint8_t*)0x7fff001fed3e = 0xc4;
    *(uint8_t*)0x7fff001fed3d = 0x97;
    *(uint8_t*)0x7fff001fed3c = 0x1d;
    *(uint8_t*)0x7fff001fed3b = 0xe4;
    *(uint8_t*)0x7fff001fed3a = 0xf2;
    *(uint8_t*)0x7fff001fed39 = 0x73;
    *(uint64_t*)0x7fff001fed38 = v3901;

    // 0x140aa15ce: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fed10 = v3922;

    // 0x140aa1615: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fed10 = 0x2b120196;

    // 0x140aa164c: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x86;
    *(uint8_t*)0x7fff001fed7e = 0xde;
    *(uint8_t*)0x7fff001fed7d = 0xbf;
    *(uint8_t*)0x7fff001fed7c = 0xbc;
    *(uint8_t*)0x7fff001fed7b = 0xb0;
    *(uint8_t*)0x7fff001fed7a = 0x34;
    *(uint8_t*)0x7fff001fed79 = 0xc2;
    *(uint64_t*)0x7fff001fed78 = v2916;

    // 0x140aa166d: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed17 = 0x95;
    *(uint8_t*)0x7fff001fed16 = 0xc6;
    *(uint8_t*)0x7fff001fed15 = 0x68;
    *(uint8_t*)0x7fff001fed14 = 0xdb;
    *(uint8_t*)0x7fff001fed13 = 0x55;
    *(uint8_t*)0x7fff001fed12 = 0x55;
    *(uint8_t*)0x7fff001fed11 = 0x8c;
    *(uint64_t*)0x7fff001fed10 = v4149;

    // 0x140aa167e: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v3788;

    // 0x140aa179d: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xa1;
    *(uint8_t*)0x7fff001fed56 = 0x3b;
    *(uint8_t*)0x7fff001fed55 = 0x68;
    *(uint8_t*)0x7fff001fed54 = 0xe2;
    *(uint8_t*)0x7fff001fed53 = 0x1b;
    *(uint8_t*)0x7fff001fed52 = 0xd;
    *(uint8_t*)0x7fff001fed51 = 0x8c;
    *(uint64_t*)0x7fff001fed50 = v4495;

    // 0x140aa17a7: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t567;
    *(uint8_t*)0x7fff001fed46 = t568;
    *(uint8_t*)0x7fff001fed45 = t569;
    *(uint8_t*)0x7fff001fed44 = t570;
    *(uint8_t*)0x7fff001fed43 = t571;
    *(uint8_t*)0x7fff001fed42 = t572;
    *(uint8_t*)0x7fff001fed41 = t573;
    *(uint64_t*)0x7fff001fed40 = v4514;

    // 0x140aa17b1: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t574;
    *(uint8_t*)0x7fff001fedae = t575;
    *(uint8_t*)0x7fff001fedad = t576;
    *(uint8_t*)0x7fff001fedac = t577;
    *(uint8_t*)0x7fff001fedab = t578;
    *(uint8_t*)0x7fff001fedaa = t579;
    *(uint8_t*)0x7fff001feda9 = t580;
    *(uint64_t*)0x7fff001feda8 = v4533;

    // 0x140aa1803: cmp r9, rcx
    *(bytes<0>*)<sym> = t581;

    // 0x140aa180e: and ecx, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x140aa1813: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t583;
    *(uint8_t*)0x7fff001fee0e = t584;
    *(uint8_t*)0x7fff001fee0d = t585;
    *(uint8_t*)0x7fff001fee0c = t586;
    *(uint8_t*)0x7fff001fee0b = t587;
    *(uint8_t*)0x7fff001fee0a = t588;
    *(uint8_t*)0x7fff001fee09 = t589;
    *(uint64_t*)0x7fff001fee08 = v4648;

    // 0x140aa1846: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4697;

    // 0x140aa1995: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x93913458a3d9db8e;

    // 0x140aa19a8: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5116;

    // 0x140aa1a9f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x586649ca64c1251d;

    // 0x140aa1ad3: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5466;

    // 0x140aa1ae1: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x1c;
    *(uint8_t*)0x7fff001fed66 = 0xa0;
    *(uint8_t*)0x7fff001fed65 = 0xeb;
    *(uint8_t*)0x7fff001fed64 = 0x1d;
    *(uint8_t*)0x7fff001fed63 = 0xb2;
    *(uint8_t*)0x7fff001fed62 = 0xe0;
    *(uint8_t*)0x7fff001fed61 = 0x56;
    *(uint64_t*)0x7fff001fed60 = v5495;

    // 0x140aa1b11: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v5323;

    // 0x140aa1b1b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t590;
    *(uint8_t*)0x7fff001fed76 = t591;
    *(uint8_t*)0x7fff001fed75 = t592;
    *(uint8_t*)0x7fff001fed74 = t593;
    *(uint8_t*)0x7fff001fed73 = t594;
    *(uint8_t*)0x7fff001fed72 = t595;
    *(uint8_t*)0x7fff001fed71 = t596;
    *(uint64_t*)0x7fff001fed70 = v5571;

    // 0x140aa1b22: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t597;
    *(uint8_t*)0x7fff001fed6e = t598;
    *(uint8_t*)0x7fff001fed6d = t599;
    *(uint8_t*)0x7fff001fed6c = t600;
    *(uint8_t*)0x7fff001fed6b = t601;
    *(uint8_t*)0x7fff001fed6a = t602;
    *(uint8_t*)0x7fff001fed69 = t603;
    *(uint64_t*)0x7fff001fed68 = v4722;

    // 0x140aa1b39: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5611;

    // 0x140aa1b85: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5706;

    // 0x140aa1bf2: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t604;
    *(uint8_t*)0x7fff001fedde = t605;
    *(uint8_t*)0x7fff001feddd = t606;
    *(uint8_t*)0x7fff001feddc = t607;
    *(uint8_t*)0x7fff001feddb = t608;
    *(uint8_t*)0x7fff001fedda = t609;
    *(uint8_t*)0x7fff001fedd9 = t610;
    *(uint64_t*)0x7fff001fedd8 = v5844;

    // 0x140aa1c24: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t611;
    *(uint8_t*)0x7fff001fee26 = t612;
    *(uint8_t*)0x7fff001fee25 = t613;
    *(uint8_t*)0x7fff001fee24 = t614;
    *(uint8_t*)0x7fff001fee23 = t615;
    *(uint8_t*)0x7fff001fee22 = t616;
    *(uint8_t*)0x7fff001fee21 = t617;
    *(uint64_t*)0x7fff001fee20 = v5898;

    // 0x140aa1c2b: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v5917;

    // 0x140aa1c37: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5938;

    // 0x140aa1c3e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t618;
    *(uint8_t*)0x7fff001fedfe = t619;
    *(uint8_t*)0x7fff001fedfd = t620;
    *(uint8_t*)0x7fff001fedfc = t621;
    *(uint8_t*)0x7fff001fedfb = t622;
    *(uint8_t*)0x7fff001fedfa = t623;
    *(uint8_t*)0x7fff001fedf9 = t624;
    *(uint64_t*)0x7fff001fedf8 = v5953;

    // 0x140aa1c5a: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t625;
    *(uint8_t*)0x7fff001fedf6 = t626;
    *(uint8_t*)0x7fff001fedf5 = t627;
    *(uint8_t*)0x7fff001fedf4 = t628;
    *(uint8_t*)0x7fff001fedf3 = t629;
    *(uint8_t*)0x7fff001fedf2 = t630;
    *(uint8_t*)0x7fff001fedf1 = t631;
    *(uint64_t*)0x7fff001fedf0 = v5994;

    // 0x140aa1c72: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v5650;

    // 0x140aa1d39: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v6269;

    // 0x140aa1d70: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t632;
    *(uint8_t*)0x7fff001fee06 = t633;
    *(uint8_t*)0x7fff001fee05 = t634;
    *(uint8_t*)0x7fff001fee04 = t635;
    *(uint8_t*)0x7fff001fee03 = t636;
    *(uint8_t*)0x7fff001fee02 = t637;
    *(uint8_t*)0x7fff001fee01 = t638;
    *(uint64_t*)0x7fff001fee00 = v6342;

    // 0x140aa1d7b: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t632;
    *(uint8_t*)0x7fff001fee46 = t633;
    *(uint8_t*)0x7fff001fee45 = t634;
    *(uint8_t*)0x7fff001fee44 = t635;
    *(uint8_t*)0x7fff001fee43 = t636;
    *(uint8_t*)0x7fff001fee42 = t637;
    *(uint8_t*)0x7fff001fee41 = t638;
    *(uint64_t*)0x7fff001fee40 = v6342;

    // 0x140aa1d7e: mov qword ptr [r10 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t639;
    *(uint8_t*)0x7fff001fee4e = t640;
    *(uint8_t*)0x7fff001fee4d = t641;
    *(uint8_t*)0x7fff001fee4c = t642;
    *(uint8_t*)0x7fff001fee4b = t643;
    *(uint8_t*)0x7fff001fee4a = t644;
    *(uint8_t*)0x7fff001fee49 = t645;
    *(uint64_t*)0x7fff001fee48 = v6330;

    // 0x140aa1db9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t646;
    *(uint8_t*)0x7fff001fee26 = t647;
    *(uint8_t*)0x7fff001fee25 = t648;
    *(uint8_t*)0x7fff001fee24 = t649;
    *(uint8_t*)0x7fff001fee23 = t650;
    *(uint8_t*)0x7fff001fee22 = t651;
    *(uint8_t*)0x7fff001fee21 = t652;
    *(uint64_t*)0x7fff001fee20 = v6415;

    // 0x140aa1dd4: mov qword ptr [r10 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t653;
    *(uint8_t*)0x7fff001fee76 = t654;
    *(uint8_t*)0x7fff001fee75 = t655;
    *(uint8_t*)0x7fff001fee74 = t656;
    *(uint8_t*)0x7fff001fee73 = t657;
    *(uint8_t*)0x7fff001fee72 = t658;
    *(uint8_t*)0x7fff001fee71 = t659;
    *(uint64_t*)0x7fff001fee70 = v6459;

    // 0x140aa1e03: mov qword ptr [r10 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t660;
    *(uint8_t*)0x7fff001feece = t661;
    *(uint8_t*)0x7fff001feecd = t662;
    *(uint8_t*)0x7fff001feecc = t663;
    *(uint8_t*)0x7fff001feecb = t664;
    *(uint8_t*)0x7fff001feeca = t665;
    *(uint8_t*)0x7fff001feec9 = t666;
    *(uint64_t*)0x7fff001feec8 = v6512;

    // 0x140aa1e35: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t667;
    *(uint8_t*)0x7fff001fef2e = t668;
    *(uint8_t*)0x7fff001fef2d = t669;
    *(uint8_t*)0x7fff001fef2c = t670;
    *(uint8_t*)0x7fff001fef2b = t671;
    *(uint8_t*)0x7fff001fef2a = t672;
    *(uint8_t*)0x7fff001fef29 = t673;
    *(uint64_t*)0x7fff001fef28 = v6565;

    // 0x140aa1eb9: mov qword ptr [r10 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6733;

    // 0x140aa1eef: mov qword ptr [r10 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t674;
    *(uint8_t*)0x7fff001fef46 = t675;
    *(uint8_t*)0x7fff001fef45 = t676;
    *(uint8_t*)0x7fff001fef44 = t677;
    *(uint8_t*)0x7fff001fef43 = t678;
    *(uint8_t*)0x7fff001fef42 = t679;
    *(uint8_t*)0x7fff001fef41 = t680;
    *(uint64_t*)0x7fff001fef40 = v6788;

    // 0x140aa1efd: mov qword ptr [r10 + 0x108], rcx
    *(uint64_t*)0x7fff001fef48 = v6807;

    // 0x140aa1f0f: mov qword ptr [r10 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t681;
    *(uint8_t*)0x7fff001fefb6 = t682;
    *(uint8_t*)0x7fff001fefb5 = t683;
    *(uint8_t*)0x7fff001fefb4 = t684;
    *(uint8_t*)0x7fff001fefb3 = t685;
    *(uint8_t*)0x7fff001fefb2 = t686;
    *(uint8_t*)0x7fff001fefb1 = t687;
    *(uint64_t*)0x7fff001fefb0 = v6824;

    // 0x140aa1fc1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t688;
    *(uint8_t*)0x7fff001fefde = t689;
    *(uint8_t*)0x7fff001fefdd = t690;
    *(uint8_t*)0x7fff001fefdc = t691;
    *(uint8_t*)0x7fff001fefdb = t692;
    *(uint8_t*)0x7fff001fefda = t693;
    *(uint8_t*)0x7fff001fefd9 = t694;
    *(uint64_t*)0x7fff001fefd8 = v7039;

    // 0x1418f7880: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t695;
    *(uint8_t*)0x7fff001fee46 = t696;
    *(uint8_t*)0x7fff001fee45 = t697;
    *(uint8_t*)0x7fff001fee44 = t698;
    *(uint8_t*)0x7fff001fee43 = t699;
    *(uint8_t*)0x7fff001fee42 = t700;
    *(uint8_t*)0x7fff001fee41 = t701;
    *(uint64_t*)0x7fff001fee40 = v7259;

    // 0x1418f7891: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t702;
    *(uint8_t*)0x7fff001fefde = t703;
    *(uint8_t*)0x7fff001fefdd = t704;
    *(uint8_t*)0x7fff001fefdc = t705;
    *(uint8_t*)0x7fff001fefdb = t706;
    *(uint8_t*)0x7fff001fefda = t707;
    *(uint8_t*)0x7fff001fefd9 = t708;
    *(uint64_t*)0x7fff001fefd8 = v7280;

    // 0x141674d2e: push rbp
    *(uint8_t*)0x7fff001fee37 = t709;
    *(uint8_t*)0x7fff001fee36 = t710;
    *(uint8_t*)0x7fff001fee35 = t711;
    *(uint8_t*)0x7fff001fee34 = t712;
    *(uint8_t*)0x7fff001fee33 = t713;
    *(uint8_t*)0x7fff001fee32 = t714;
    *(uint8_t*)0x7fff001fee31 = t715;
    *(uint64_t*)0x7fff001fee30 = v7250;

    // 0x141674d49: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v7343;

    // 0x141674d7a: cmp r10, rsi
    *(bytes<0>*)<sym> = t716;

    // 0x141674daf: cmp r10, rsi
    *(bytes<0>*)<sym> = t717;

    // 0x141674db9: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v7436;

    // 0x141674e28: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t718;
    *(uint8_t*)0x7fff001fee1e = t719;
    *(uint8_t*)0x7fff001fee1d = t720;
    *(uint8_t*)0x7fff001fee1c = t721;
    *(uint8_t*)0x7fff001fee1b = t722;
    *(uint8_t*)0x7fff001fee1a = t723;
    *(uint8_t*)0x7fff001fee19 = t724;
    *(uint64_t*)0x7fff001fee18 = v7573;

    // 0x141674e36: cmp r10, rcx
    *(bytes<0>*)<sym> = t725;

    // 0x141674e47: cmp r10, rcx
    *(bytes<0>*)<sym> = t726;

    // 0x141674e4d: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t727;
    *(uint8_t*)0x7fff001fee0e = t728;
    *(uint8_t*)0x7fff001fee0d = t729;
    *(uint8_t*)0x7fff001fee0c = t730;
    *(uint8_t*)0x7fff001fee0b = t731;
    *(uint8_t*)0x7fff001fee0a = t732;
    *(uint8_t*)0x7fff001fee09 = t733;
    *(uint64_t*)0x7fff001fee08 = v7358;

    // 0x141674ef3: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7733;

    // 0x141674f47: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x60197a95720cc6d;

    // 0x141674f4a: mov ecx, eax
    *(bytes<0>*)<sym> = t734;

    // 0x141674f5c: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7926;

    // 0x141674f63: movzx ecx, sil
    *(bytes<0>*)<sym> = t735;
    *(bytes<0>*)<sym> = t736;

    // 0x141674f67: and ecx, 1
    *(bytes<0>*)<sym> = t737;

    // 0x141674f6d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t738;
    *(uint8_t*)0x7fff001fed9e = t739;
    *(uint8_t*)0x7fff001fed9d = t740;
    *(uint8_t*)0x7fff001fed9c = t741;
    *(uint8_t*)0x7fff001fed9b = t742;
    *(uint8_t*)0x7fff001fed9a = t743;
    *(uint8_t*)0x7fff001fed99 = t744;
    *(uint64_t*)0x7fff001fed98 = v7963;

    // 0x141675030: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v7688;

    // 0x14167506f: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t745;
    *(uint8_t*)0x7fff001fed96 = t746;
    *(uint8_t*)0x7fff001fed95 = t747;
    *(uint8_t*)0x7fff001fed94 = t748;
    *(uint8_t*)0x7fff001fed93 = t749;
    *(uint8_t*)0x7fff001fed92 = t750;
    *(uint8_t*)0x7fff001fed91 = t751;
    *(uint64_t*)0x7fff001fed90 = v8246;

    // 0x141675079: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8261;

    // 0x1416750ce: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xda6089452083b087;

    // 0x141675103: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v8424;

    // 0x141675186: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t752;
    *(uint8_t*)0x7fff001feda6 = t753;
    *(uint8_t*)0x7fff001feda5 = t754;
    *(uint8_t*)0x7fff001feda4 = t755;
    *(uint8_t*)0x7fff001feda3 = t756;
    *(uint8_t*)0x7fff001feda2 = t757;
    *(uint8_t*)0x7fff001feda1 = t758;
    *(uint64_t*)0x7fff001feda0 = v8382;

    // 0x1416751d4: mov edx, r14d
    *(bytes<0>*)<sym> = t759;

    // 0x1416751d7: and edx, r15d
    *(bytes<0>*)<sym> = t760;

    // 0x1416751da: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t761;
    *(uint8_t*)0x7fff001fedc6 = t762;
    *(uint8_t*)0x7fff001fedc5 = t763;
    *(uint8_t*)0x7fff001fedc4 = t764;
    *(uint8_t*)0x7fff001fedc3 = t765;
    *(uint8_t*)0x7fff001fedc2 = t766;
    *(uint8_t*)0x7fff001fedc1 = t767;
    *(uint64_t*)0x7fff001fedc0 = v8682;

    // 0x14167521f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t768;
    *(uint8_t*)0x7fff001fedfe = t769;
    *(uint8_t*)0x7fff001fedfd = t770;
    *(uint8_t*)0x7fff001fedfc = t771;
    *(uint8_t*)0x7fff001fedfb = t772;
    *(uint8_t*)0x7fff001fedfa = t773;
    *(uint8_t*)0x7fff001fedf9 = t774;
    *(uint64_t*)0x7fff001fedf8 = v8768;

    // 0x141675230: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t775;
    *(uint8_t*)0x7fff001fedae = t776;
    *(uint8_t*)0x7fff001fedad = t777;
    *(uint8_t*)0x7fff001fedac = t778;
    *(uint8_t*)0x7fff001fedab = t779;
    *(uint8_t*)0x7fff001fedaa = t780;
    *(uint8_t*)0x7fff001feda9 = t781;
    *(uint64_t*)0x7fff001feda8 = v8783;

    // 0x14167523f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t782;
    *(uint8_t*)0x7fff001fedd6 = t783;
    *(uint8_t*)0x7fff001fedd5 = t784;
    *(uint8_t*)0x7fff001fedd4 = t785;
    *(uint8_t*)0x7fff001fedd3 = t786;
    *(uint8_t*)0x7fff001fedd2 = t787;
    *(uint8_t*)0x7fff001fedd1 = t788;
    *(uint64_t*)0x7fff001fedd0 = v8796;

    // 0x14167524b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t789;
    *(uint8_t*)0x7fff001fedce = t790;
    *(uint8_t*)0x7fff001fedcd = t791;
    *(uint8_t*)0x7fff001fedcc = t792;
    *(uint8_t*)0x7fff001fedcb = t793;
    *(uint8_t*)0x7fff001fedca = t794;
    *(uint8_t*)0x7fff001fedc9 = t795;
    *(uint64_t*)0x7fff001fedc8 = v8809;

    // 0x14167524f: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v6843;

    // 0x14167525b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t796;
    *(uint8_t*)0x7fff001fedb6 = t797;
    *(uint8_t*)0x7fff001fedb5 = t798;
    *(uint8_t*)0x7fff001fedb4 = t799;
    *(uint8_t*)0x7fff001fedb3 = t800;
    *(uint8_t*)0x7fff001fedb2 = t801;
    *(uint8_t*)0x7fff001fedb1 = t802;
    *(uint64_t*)0x7fff001fedb0 = v8833;

    // 0x14167526d: mov qword ptr [rcx + rbx], rdx
    *(uint8_t*)0x7fff001fed87 = t803;
    *(uint8_t*)0x7fff001fed86 = t804;
    *(uint8_t*)0x7fff001fed85 = t805;
    *(uint8_t*)0x7fff001fed84 = t806;
    *(uint8_t*)0x7fff001fed83 = t807;
    *(uint8_t*)0x7fff001fed82 = t808;
    *(uint8_t*)0x7fff001fed81 = t809;
    *(uint64_t*)0x7fff001fed80 = v8848;

    // 0x141675271: and r9d, r15d
    *(bytes<0>*)<sym> = t810;

    // 0x141675346: mov edi, r12d
    *(bytes<0>*)<sym> = t811;

    // 0x14167535d: movzx edi, dil
    *(bytes<0>*)<sym> = t812;
    *(bytes<0>*)<sym> = t813;

    // 0x141675361: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t814;
    *(uint8_t*)0x7fff001fee1e = t815;
    *(uint8_t*)0x7fff001fee1d = t816;
    *(uint8_t*)0x7fff001fee1c = t817;
    *(uint8_t*)0x7fff001fee1b = t818;
    *(uint8_t*)0x7fff001fee1a = t819;
    *(uint8_t*)0x7fff001fee19 = t820;
    *(uint64_t*)0x7fff001fee18 = v9140;

    // 0x1416753ae: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdcf31c4c75cb70ed;

    // 0x1416753e3: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v9294;

    // 0x141675417: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v9348;

    // 0x141675482: movzx ecx, cl
    *(bytes<0>*)<sym> = t821;
    *(bytes<0>*)<sym> = t822;

    // 0x141675485: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t823;
    *(uint8_t*)0x7fff001fee2e = t824;
    *(uint8_t*)0x7fff001fee2d = t825;
    *(uint8_t*)0x7fff001fee2c = t826;
    *(uint8_t*)0x7fff001fee2b = t827;
    *(uint8_t*)0x7fff001fee2a = t828;
    *(uint8_t*)0x7fff001fee29 = t829;
    *(uint64_t*)0x7fff001fee28 = v9504;

    // 0x1416754d6: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t830;
    *(uint8_t*)0x7fff001fee16 = t831;
    *(uint8_t*)0x7fff001fee15 = t832;
    *(uint8_t*)0x7fff001fee14 = t833;
    *(uint8_t*)0x7fff001fee13 = t834;
    *(uint8_t*)0x7fff001fee12 = t835;
    *(uint8_t*)0x7fff001fee11 = t836;
    *(uint64_t*)0x7fff001fee10 = v9589;

    // 0x14167558d: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fee47 = t837;
    *(uint8_t*)0x7fff001fee46 = t838;
    *(uint8_t*)0x7fff001fee45 = t839;
    *(uint8_t*)0x7fff001fee44 = t840;
    *(uint8_t*)0x7fff001fee43 = t841;
    *(uint8_t*)0x7fff001fee42 = t842;
    *(uint8_t*)0x7fff001fee41 = t843;
    *(uint64_t*)0x7fff001fee40 = v9798;

    // 0x141675590: mov qword ptr [rax + 8], r11
    *(uint8_t*)0x7fff001fee4f = t844;
    *(uint8_t*)0x7fff001fee4e = t845;
    *(uint8_t*)0x7fff001fee4d = t846;
    *(uint8_t*)0x7fff001fee4c = t847;
    *(uint8_t*)0x7fff001fee4b = t848;
    *(uint8_t*)0x7fff001fee4a = t849;
    *(uint8_t*)0x7fff001fee49 = t850;
    *(uint64_t*)0x7fff001fee48 = v9780;

    // 0x1416755b7: mov qword ptr [rax + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t851;
    *(uint8_t*)0x7fff001feece = t852;
    *(uint8_t*)0x7fff001feecd = t853;
    *(uint8_t*)0x7fff001feecc = t854;
    *(uint8_t*)0x7fff001feecb = t855;
    *(uint8_t*)0x7fff001feeca = t856;
    *(uint8_t*)0x7fff001feec9 = t857;
    *(uint64_t*)0x7fff001feec8 = v9846;

    // 0x1416755c2: mov qword ptr [rax + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v9861;

    // 0x1416755d0: mov qword ptr [rax + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t858;
    *(uint8_t*)0x7fff001fef66 = t859;
    *(uint8_t*)0x7fff001fef65 = t860;
    *(uint8_t*)0x7fff001fef64 = t861;
    *(uint8_t*)0x7fff001fef63 = t862;
    *(uint8_t*)0x7fff001fef62 = t863;
    *(uint8_t*)0x7fff001fef61 = t864;
    *(uint64_t*)0x7fff001fef60 = v9874;

    // 0x1416755d7: mov qword ptr [rax + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t865;
    *(uint8_t*)0x7fff001fef9e = t866;
    *(uint8_t*)0x7fff001fef9d = t867;
    *(uint8_t*)0x7fff001fef9c = t868;
    *(uint8_t*)0x7fff001fef9b = t869;
    *(uint8_t*)0x7fff001fef9a = t870;
    *(uint8_t*)0x7fff001fef99 = t871;
    *(uint64_t*)0x7fff001fef98 = v9667;

    // 0x141675634: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t872;
    *(uint8_t*)0x7fff001fefb6 = t873;
    *(uint8_t*)0x7fff001fefb5 = t874;
    *(uint8_t*)0x7fff001fefb4 = t875;
    *(uint8_t*)0x7fff001fefb3 = t876;
    *(uint8_t*)0x7fff001fefb2 = t877;
    *(uint8_t*)0x7fff001fefb1 = t878;
    *(uint64_t*)0x7fff001fefb0 = v9991;

    // 0x141675668: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t879;
    *(uint8_t*)0x7fff001fefde = t880;
    *(uint8_t*)0x7fff001fefdd = t881;
    *(uint8_t*)0x7fff001fefdc = t882;
    *(uint8_t*)0x7fff001fefdb = t883;
    *(uint8_t*)0x7fff001fefda = t884;
    *(uint8_t*)0x7fff001fefd9 = t885;
    *(uint64_t*)0x7fff001fefd8 = v10052;

    // 0x1416f43b7: push rbp
    *(uint8_t*)0x7fff001fee37 = t886;
    *(uint8_t*)0x7fff001fee36 = t887;
    *(uint8_t*)0x7fff001fee35 = t888;
    *(uint8_t*)0x7fff001fee34 = t889;
    *(uint8_t*)0x7fff001fee33 = t890;
    *(uint8_t*)0x7fff001fee32 = t891;
    *(uint8_t*)0x7fff001fee31 = t892;
    *(uint64_t*)0x7fff001fee30 = v10213;

    // 0x1416f43ca: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v10240;

    // 0x1416f43f5: cmp r15, rax
    *(bytes<0>*)<sym> = t893;

    // 0x1416f4408: cmp r15, rdx
    *(bytes<0>*)<sym> = t894;

    // 0x1416f4418: cmp r15, rdx
    *(bytes<0>*)<sym> = t895;

    // 0x1416f4423: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10309;

    // 0x1416f442a: movzx edx, dl
    *(bytes<0>*)<sym> = t896;
    *(bytes<0>*)<sym> = t897;

    // 0x1416f4470: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t898;
    *(uint8_t*)0x7fff001fee2e = t899;
    *(uint8_t*)0x7fff001fee2d = t900;
    *(uint8_t*)0x7fff001fee2c = t901;
    *(uint8_t*)0x7fff001fee2b = t902;
    *(uint8_t*)0x7fff001fee2a = t903;
    *(uint8_t*)0x7fff001fee29 = t904;
    *(uint64_t*)0x7fff001fee28 = v10392;

    // 0x1416f454a: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x1e;
    *(uint8_t*)0x7fff001fedc6 = 0xa8;
    *(uint8_t*)0x7fff001fedc5 = 0x3d;
    *(uint8_t*)0x7fff001fedc4 = 0x18;
    *(uint8_t*)0x7fff001fedc3 = 0xd9;
    *(uint8_t*)0x7fff001fedc2 = 0x17;
    *(uint8_t*)0x7fff001fedc1 = 0x63;
    *(uint64_t*)0x7fff001fedc0 = v10649;

    // 0x1416f459c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5d39a44fe819f90d;

    // 0x1416f45ac: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10765;

    // 0x1416f4658: mov r11d, r15d
    *(bytes<0>*)<sym> = t905;

    // 0x1416f465b: and r11d, eax
    *(bytes<0>*)<sym> = t906;

    // 0x1416f465e: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t907;
    *(uint8_t*)0x7fff001fedce = t908;
    *(uint8_t*)0x7fff001fedcd = t909;
    *(uint8_t*)0x7fff001fedcc = t910;
    *(uint8_t*)0x7fff001fedcb = t911;
    *(uint8_t*)0x7fff001fedca = t912;
    *(uint8_t*)0x7fff001fedc9 = t913;
    *(uint64_t*)0x7fff001fedc8 = v10978;

    // 0x1416f46b7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x73040efc5fe2b66d;

    // 0x1416f46eb: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v11147;

    // 0x1416f46f9: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x60;
    *(uint8_t*)0x7fff001fedde = 0xd9;
    *(uint8_t*)0x7fff001feddd = 0xf;
    *(uint8_t*)0x7fff001feddc = 0xd6;
    *(uint8_t*)0x7fff001feddb = 0x8b;
    *(uint8_t*)0x7fff001fedda = 0xe1;
    *(uint8_t*)0x7fff001fedd9 = 0x61;
    *(uint64_t*)0x7fff001fedd8 = v11176;

    // 0x1416f47c6: mov edx, r15d
    *(bytes<0>*)<sym> = t905;

    // 0x1416f47d9: movzx edx, dl
    *(bytes<0>*)<sym> = t914;
    *(bytes<0>*)<sym> = t915;

    // 0x1416f47dc: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t916;
    *(uint8_t*)0x7fff001fede6 = t917;
    *(uint8_t*)0x7fff001fede5 = t918;
    *(uint8_t*)0x7fff001fede4 = t919;
    *(uint8_t*)0x7fff001fede3 = t920;
    *(uint8_t*)0x7fff001fede2 = t921;
    *(uint8_t*)0x7fff001fede1 = t922;
    *(uint64_t*)0x7fff001fede0 = v11443;

    // 0x1416f4826: cmp rbx, rcx
    *(bytes<0>*)<sym> = t923;

    // 0x1416f4832: movzx ecx, dl
    *(bytes<0>*)<sym> = t924;
    *(bytes<0>*)<sym> = t925;

    // 0x1416f4835: and edi, ecx
    *(bytes<0>*)<sym> = t926;

    // 0x1416f483a: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t927;
    *(uint8_t*)0x7fff001fedee = t928;
    *(uint8_t*)0x7fff001feded = t929;
    *(uint8_t*)0x7fff001fedec = t930;
    *(uint8_t*)0x7fff001fedeb = t931;
    *(uint8_t*)0x7fff001fedea = t932;
    *(uint8_t*)0x7fff001fede9 = t933;
    *(uint64_t*)0x7fff001fede8 = v11553;

    // 0x1416f488e: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t934;
    *(uint8_t*)0x7fff001fee0e = t935;
    *(uint8_t*)0x7fff001fee0d = t936;
    *(uint8_t*)0x7fff001fee0c = t937;
    *(uint8_t*)0x7fff001fee0b = t938;
    *(uint8_t*)0x7fff001fee0a = t939;
    *(uint8_t*)0x7fff001fee09 = t940;
    *(uint64_t*)0x7fff001fee08 = v10255;

    // 0x1416f4892: cmp r15, rax
    *(bytes<0>*)<sym> = t941;

    // 0x1416f48c2: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t942;
    *(uint8_t*)0x7fff001fee26 = t943;
    *(uint8_t*)0x7fff001fee25 = t944;
    *(uint8_t*)0x7fff001fee24 = t945;
    *(uint8_t*)0x7fff001fee23 = t946;
    *(uint8_t*)0x7fff001fee22 = t947;
    *(uint8_t*)0x7fff001fee21 = t948;
    *(uint64_t*)0x7fff001fee20 = v11724;

    // 0x1416f48cb: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t949;
    *(uint8_t*)0x7fff001fedfe = t950;
    *(uint8_t*)0x7fff001fedfd = t951;
    *(uint8_t*)0x7fff001fedfc = t952;
    *(uint8_t*)0x7fff001fedfb = t953;
    *(uint8_t*)0x7fff001fedfa = t954;
    *(uint8_t*)0x7fff001fedf9 = t955;
    *(uint64_t*)0x7fff001fedf8 = v11737;

    // 0x1416f48d7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t956;
    *(uint8_t*)0x7fff001fedf6 = t957;
    *(uint8_t*)0x7fff001fedf5 = t958;
    *(uint8_t*)0x7fff001fedf4 = t959;
    *(uint8_t*)0x7fff001fedf3 = t960;
    *(uint8_t*)0x7fff001fedf2 = t961;
    *(uint8_t*)0x7fff001fedf1 = t962;
    *(uint64_t*)0x7fff001fedf0 = v11750;

    // 0x1416f48e9: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001ff00f = t963;
    *(uint8_t*)0x7fff001ff00e = t964;
    *(uint8_t*)0x7fff001ff00d = t965;
    *(uint8_t*)0x7fff001ff00c = t966;
    *(uint8_t*)0x7fff001ff00b = t967;
    *(uint8_t*)0x7fff001ff00a = t968;
    *(uint8_t*)0x7fff001ff009 = t969;
    *(uint64_t*)0x7fff001ff008 = v11765;

    // 0x1416f496c: mov r10d, r15d
    *(bytes<0>*)<sym> = t905;

    // 0x1416f4986: movzx r10d, r10b
    *(bytes<0>*)<sym> = t970;
    *(bytes<0>*)<sym> = t971;

    // 0x1416f498a: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t972;
    *(uint8_t*)0x7fff001fee2e = t973;
    *(uint8_t*)0x7fff001fee2d = t974;
    *(uint8_t*)0x7fff001fee2c = t975;
    *(uint8_t*)0x7fff001fee2b = t976;
    *(uint8_t*)0x7fff001fee2a = t977;
    *(uint8_t*)0x7fff001fee29 = t978;
    *(uint64_t*)0x7fff001fee28 = v11955;

    // 0x1416f49a3: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v10203;

    // 0x1416f49db: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd5c84de86e97ab89;

    // 0x1416f4a4a: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t979;
    *(uint8_t*)0x7fff001fee16 = t980;
    *(uint8_t*)0x7fff001fee15 = t981;
    *(uint8_t*)0x7fff001fee14 = t982;
    *(uint8_t*)0x7fff001fee13 = t983;
    *(uint8_t*)0x7fff001fee12 = t984;
    *(uint8_t*)0x7fff001fee11 = t985;
    *(uint64_t*)0x7fff001fee10 = v12215;

    // 0x1416f4a61: movzx eax, al
    *(bytes<0>*)<sym> = t986;
    *(bytes<0>*)<sym> = t987;

    // 0x1416f4a64: and eax, 1
    *(bytes<0>*)<sym> = t988;

    // 0x1416f4ac3: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t979;
    *(uint8_t*)0x7fff001fee46 = t980;
    *(uint8_t*)0x7fff001fee45 = t981;
    *(uint8_t*)0x7fff001fee44 = t982;
    *(uint8_t*)0x7fff001fee43 = t983;
    *(uint8_t*)0x7fff001fee42 = t984;
    *(uint8_t*)0x7fff001fee41 = t985;
    *(uint64_t*)0x7fff001fee40 = v12215;

    // 0x1416f4ac7: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t989;
    *(uint8_t*)0x7fff001fee4e = t990;
    *(uint8_t*)0x7fff001fee4d = t991;
    *(uint8_t*)0x7fff001fee4c = t992;
    *(uint8_t*)0x7fff001fee4b = t993;
    *(uint8_t*)0x7fff001fee4a = t994;
    *(uint8_t*)0x7fff001fee49 = t995;
    *(uint64_t*)0x7fff001fee48 = v12367;

    // 0x1416f4b68: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t996;
    *(uint8_t*)0x7fff001fefde = t997;
    *(uint8_t*)0x7fff001fefdd = t998;
    *(uint8_t*)0x7fff001fefdc = t999;
    *(uint8_t*)0x7fff001fefdb = t1000;
    *(uint8_t*)0x7fff001fefda = t1001;
    *(uint8_t*)0x7fff001fefd9 = t1002;
    *(uint64_t*)0x7fff001fefd8 = v12585;

    // 0x1416f4b9b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t1003;
    *(uint8_t*)0x7fff001fefe6 = t1004;
    *(uint8_t*)0x7fff001fefe5 = t1005;
    *(uint8_t*)0x7fff001fefe4 = t1006;
    *(uint8_t*)0x7fff001fefe3 = t1007;
    *(uint8_t*)0x7fff001fefe2 = t1008;
    *(uint8_t*)0x7fff001fefe1 = t1009;
    *(uint64_t*)0x7fff001fefe0 = v12640;

    // 0x1403edd1c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x1403edd20;

    // 0x140478022: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x140478027;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t1010;
    *(uint8_t*)0x7fff001fee3e = t1011;
    *(uint8_t*)0x7fff001fee3d = t1012;
    *(uint8_t*)0x7fff001fee3c = t1013;
    *(uint8_t*)0x7fff001fee3b = t1014;
    *(uint8_t*)0x7fff001fee3a = t1015;
    *(uint8_t*)0x7fff001fee39 = t1016;
    *(uint64_t*)0x7fff001fee38 = v12865;

    // 0x14038d2b5: movups xmmword ptr [rsp + 0x10], xmm2
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038d2ba: movups xmmword ptr [rsp + 0x20], xmm12
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t1017;
    *(uint8_t*)0x7fff001fee66 = t1018;
    *(uint8_t*)0x7fff001fee65 = t1019;
    *(uint8_t*)0x7fff001fee64 = t1020;
    *(uint8_t*)0x7fff001fee63 = t1021;
    *(uint8_t*)0x7fff001fee62 = t1022;
    *(uint8_t*)0x7fff001fee61 = t1023;
    *(uint64_t*)0x7fff001fee60 = v12871;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v12875;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t1024;
    *(uint8_t*)0x7fff001fee86 = t1025;
    *(uint8_t*)0x7fff001fee85 = t1026;
    *(uint8_t*)0x7fff001fee84 = t1027;
    *(uint8_t*)0x7fff001fee83 = t1028;
    *(uint8_t*)0x7fff001fee82 = t1029;
    *(uint8_t*)0x7fff001fee81 = t1030;
    *(uint64_t*)0x7fff001fee80 = v12877;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t1031;
    *(uint8_t*)0x7fff001feebe = t1032;
    *(uint8_t*)0x7fff001feebd = t1033;
    *(uint8_t*)0x7fff001feebc = t1034;
    *(uint8_t*)0x7fff001feebb = t1035;
    *(uint8_t*)0x7fff001feeba = t1036;
    *(uint8_t*)0x7fff001feeb9 = t1037;
    *(uint64_t*)0x7fff001feeb8 = v12885;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v12897;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v13151;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v13165;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v13199;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v13212;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t1038;
    *(uint8_t*)0x7fff001fee1e = t1039;
    *(uint8_t*)0x7fff001fee1d = t1040;
    *(uint8_t*)0x7fff001fee1c = t1041;
    *(uint8_t*)0x7fff001fee1b = t1042;
    *(uint8_t*)0x7fff001fee1a = t1043;
    *(uint8_t*)0x7fff001fee19 = t1044;
    *(uint64_t*)0x7fff001fee18 = v12915;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v13274;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t1045;
    *(uint8_t*)0x7fff001fef1e = t1046;
    *(uint8_t*)0x7fff001fef1d = t1047;
    *(uint8_t*)0x7fff001fef1c = t1048;
    *(uint8_t*)0x7fff001fef1b = t1049;
    *(uint8_t*)0x7fff001fef1a = t1050;
    *(uint8_t*)0x7fff001fef19 = t1051;
    *(uint64_t*)0x7fff001fef18 = v12895;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v13290;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t1052;
    *(uint8_t*)0x7fff001fef2e = t1053;
    *(uint8_t*)0x7fff001fef2d = t1054;
    *(uint8_t*)0x7fff001fef2c = t1055;
    *(uint8_t*)0x7fff001fef2b = t1056;
    *(uint8_t*)0x7fff001fef2a = t1057;
    *(uint8_t*)0x7fff001fef29 = t1058;
    *(uint64_t*)0x7fff001fef28 = v12899;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t1059;
    *(uint8_t*)0x7fff001fef36 = t1060;
    *(uint8_t*)0x7fff001fef35 = t1061;
    *(uint8_t*)0x7fff001fef34 = t1062;
    *(uint8_t*)0x7fff001fef33 = t1063;
    *(uint8_t*)0x7fff001fef32 = t1064;
    *(uint8_t*)0x7fff001fef31 = t1065;
    *(uint64_t*)0x7fff001fef30 = v12901;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v12903;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t1066;
    *(uint8_t*)0x7fff001fef56 = t1067;
    *(uint8_t*)0x7fff001fef55 = t1068;
    *(uint8_t*)0x7fff001fef54 = t1069;
    *(uint8_t*)0x7fff001fef53 = t1070;
    *(uint8_t*)0x7fff001fef52 = t1071;
    *(uint8_t*)0x7fff001fef51 = t1072;
    *(uint64_t*)0x7fff001fef50 = v12907;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v12909;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t1073;
    *(uint8_t*)0x7fff001fef86 = t1074;
    *(uint8_t*)0x7fff001fef85 = t1075;
    *(uint8_t*)0x7fff001fef84 = t1076;
    *(uint8_t*)0x7fff001fef83 = t1077;
    *(uint8_t*)0x7fff001fef82 = t1078;
    *(uint8_t*)0x7fff001fef81 = t1079;
    *(uint64_t*)0x7fff001fef80 = v13287;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t1080;
    *(uint8_t*)0x7fff001fef8e = t1081;
    *(uint8_t*)0x7fff001fef8d = t1082;
    *(uint8_t*)0x7fff001fef8c = t1083;
    *(uint8_t*)0x7fff001fef8b = t1084;
    *(uint8_t*)0x7fff001fef8a = t1085;
    *(uint8_t*)0x7fff001fef89 = t1086;
    *(uint64_t*)0x7fff001fef88 = v12917;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t1087;
    *(uint8_t*)0x7fff001fefa6 = t1088;
    *(uint8_t*)0x7fff001fefa5 = t1089;
    *(uint8_t*)0x7fff001fefa4 = t1090;
    *(uint8_t*)0x7fff001fefa3 = t1091;
    *(uint8_t*)0x7fff001fefa2 = t1092;
    *(uint8_t*)0x7fff001fefa1 = t1093;
    *(uint64_t*)0x7fff001fefa0 = v12921;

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

    // 0x14267f647: mov qword ptr [r12 + 0x190], 0xffffffffffffffd0
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffffd0;

    // 0x14267f65a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x40;
    *(uint8_t*)0x7fff001fefd2 = 0x41;
    *(uint8_t*)0x7fff001fefd1 = 0x9a;
    *(uint64_t*)0x7fff001fefd0 = v13590;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v13612;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1094;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = v12978;
    *(uint8_t*)0x7fff001fee16 = v12979;
    *(uint8_t*)0x7fff001fee15 = v12980;
    *(uint8_t*)0x7fff001fee14 = v12981;
    *(uint8_t*)0x7fff001fee13 = v12982;
    *(uint8_t*)0x7fff001fee12 = v12983;
    *(uint8_t*)0x7fff001fee11 = v12984;
    *(uint8_t*)0x7fff001fee0f = v12959;
    *(uint8_t*)0x7fff001fee0e = v12960;
    *(uint8_t*)0x7fff001fee0d = v12961;
    *(uint8_t*)0x7fff001fee0c = v12962;
    *(uint8_t*)0x7fff001fee0b = v12963;
    *(uint8_t*)0x7fff001fee0a = v12964;
    *(uint8_t*)0x7fff001fee09 = v12965;
    *(uint128_t*)0x7fff001fee08 = v13645;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1095;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = v13008;
    *(uint8_t*)0x7fff001fee36 = v13009;
    *(uint8_t*)0x7fff001fee35 = v13010;
    *(uint8_t*)0x7fff001fee34 = v13011;
    *(uint8_t*)0x7fff001fee33 = v13012;
    *(uint8_t*)0x7fff001fee32 = v13013;
    *(uint8_t*)0x7fff001fee31 = v13014;
    *(uint8_t*)0x7fff001fee2f = v12989;
    *(uint8_t*)0x7fff001fee2e = v12990;
    *(uint8_t*)0x7fff001fee2d = v12991;
    *(uint8_t*)0x7fff001fee2c = v12992;
    *(uint8_t*)0x7fff001fee2b = v12993;
    *(uint8_t*)0x7fff001fee2a = v12994;
    *(uint8_t*)0x7fff001fee29 = v12995;
    *(uint128_t*)0x7fff001fee28 = v13722;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint128_t*)0x7fff001fee38 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1096;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = v13049;
    *(uint8_t*)0x7fff001fee56 = v13050;
    *(uint8_t*)0x7fff001fee55 = v13051;
    *(uint8_t*)0x7fff001fee54 = v13052;
    *(uint8_t*)0x7fff001fee53 = v13053;
    *(uint8_t*)0x7fff001fee52 = v13054;
    *(uint8_t*)0x7fff001fee51 = v13055;
    *(uint8_t*)0x7fff001fee4f = v13038;
    *(uint8_t*)0x7fff001fee4e = v13039;
    *(uint8_t*)0x7fff001fee4d = v13040;
    *(uint8_t*)0x7fff001fee4c = v13041;
    *(uint8_t*)0x7fff001fee4b = v13042;
    *(uint8_t*)0x7fff001fee4a = v13043;
    *(uint8_t*)0x7fff001fee49 = v13044;
    *(uint128_t*)0x7fff001fee48 = v13799;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1097;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = v13155;
    *(uint8_t*)0x7fff001fee96 = v13156;
    *(uint8_t*)0x7fff001fee95 = v13157;
    *(uint8_t*)0x7fff001fee94 = v13158;
    *(uint8_t*)0x7fff001fee93 = v13159;
    *(uint8_t*)0x7fff001fee92 = v13160;
    *(uint8_t*)0x7fff001fee91 = v13161;
    *(uint8_t*)0x7fff001fee8f = v13117;
    *(uint8_t*)0x7fff001fee8e = v13118;
    *(uint8_t*)0x7fff001fee8d = v13119;
    *(uint8_t*)0x7fff001fee8c = v13120;
    *(uint8_t*)0x7fff001fee8b = v13121;
    *(uint8_t*)0x7fff001fee8a = v13122;
    *(uint8_t*)0x7fff001fee89 = v13123;
    *(uint128_t*)0x7fff001fee88 = v13952;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x40;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x3d;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1098;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = v13345;
    *(uint8_t*)0x7fff001feef6 = v13346;
    *(uint8_t*)0x7fff001feef5 = v13347;
    *(uint8_t*)0x7fff001feef4 = v13348;
    *(uint8_t*)0x7fff001feef3 = v13349;
    *(uint8_t*)0x7fff001feef2 = v13350;
    *(uint8_t*)0x7fff001feef1 = v13351;
    *(uint8_t*)0x7fff001feeef = v13334;
    *(uint8_t*)0x7fff001feeee = v13335;
    *(uint8_t*)0x7fff001feeed = v13336;
    *(uint8_t*)0x7fff001feeec = v13337;
    *(uint8_t*)0x7fff001feeeb = v13338;
    *(uint8_t*)0x7fff001feeea = v13339;
    *(uint8_t*)0x7fff001feee9 = v13340;
    *(uint128_t*)0x7fff001feee8 = v14181;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1099;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef07 = v13367;
    *(uint8_t*)0x7fff001fef06 = v13368;
    *(uint8_t*)0x7fff001fef05 = v13369;
    *(uint8_t*)0x7fff001fef04 = v13370;
    *(uint8_t*)0x7fff001fef03 = v13371;
    *(uint8_t*)0x7fff001fef02 = v13372;
    *(uint8_t*)0x7fff001fef01 = v13373;
    *(uint8_t*)0x7fff001feeff = v13356;
    *(uint8_t*)0x7fff001feefe = v13357;
    *(uint8_t*)0x7fff001feefd = v13358;
    *(uint8_t*)0x7fff001feefc = v13359;
    *(uint8_t*)0x7fff001feefb = v13360;
    *(uint8_t*)0x7fff001feefa = v13361;
    *(uint8_t*)0x7fff001feef9 = v13362;
    *(uint128_t*)0x7fff001feef8 = v14220;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1100;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef27 = v13408;
    *(uint8_t*)0x7fff001fef26 = v13409;
    *(uint8_t*)0x7fff001fef25 = v13410;
    *(uint8_t*)0x7fff001fef24 = v13411;
    *(uint8_t*)0x7fff001fef23 = v13412;
    *(uint8_t*)0x7fff001fef22 = v13413;
    *(uint8_t*)0x7fff001fef21 = v13414;
    *(uint8_t*)0x7fff001fef1f = v13389;
    *(uint8_t*)0x7fff001fef1e = v13390;
    *(uint8_t*)0x7fff001fef1d = v13391;
    *(uint8_t*)0x7fff001fef1c = v13392;
    *(uint8_t*)0x7fff001fef1b = v13393;
    *(uint8_t*)0x7fff001fef1a = v13394;
    *(uint8_t*)0x7fff001fef19 = v13395;
    *(uint128_t*)0x7fff001fef18 = v14297;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1101;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef57 = v13468;
    *(uint8_t*)0x7fff001fef56 = v13469;
    *(uint8_t*)0x7fff001fef55 = v13470;
    *(uint8_t*)0x7fff001fef54 = v13471;
    *(uint8_t*)0x7fff001fef53 = v13472;
    *(uint8_t*)0x7fff001fef52 = v13473;
    *(uint8_t*)0x7fff001fef51 = v13474;
    *(uint8_t*)0x7fff001fef4f = v13449;
    *(uint8_t*)0x7fff001fef4e = v13450;
    *(uint8_t*)0x7fff001fef4d = v13451;
    *(uint8_t*)0x7fff001fef4c = v13452;
    *(uint8_t*)0x7fff001fef4b = v13453;
    *(uint8_t*)0x7fff001fef4a = v13454;
    *(uint8_t*)0x7fff001fef49 = v13455;
    *(uint128_t*)0x7fff001fef48 = v14412;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1102;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef67 = v13498;
    *(uint8_t*)0x7fff001fef66 = v13499;
    *(uint8_t*)0x7fff001fef65 = v13500;
    *(uint8_t*)0x7fff001fef64 = v13501;
    *(uint8_t*)0x7fff001fef63 = v13502;
    *(uint8_t*)0x7fff001fef62 = v13503;
    *(uint8_t*)0x7fff001fef61 = v13504;
    *(uint8_t*)0x7fff001fef5f = v13479;
    *(uint8_t*)0x7fff001fef5e = v13480;
    *(uint8_t*)0x7fff001fef5d = v13481;
    *(uint8_t*)0x7fff001fef5c = v13482;
    *(uint8_t*)0x7fff001fef5b = v13483;
    *(uint8_t*)0x7fff001fef5a = v13484;
    *(uint8_t*)0x7fff001fef59 = v13485;
    *(uint128_t*)0x7fff001fef58 = v14451;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1103;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef77 = v13509;
    *(uint8_t*)0x7fff001fef76 = v13510;
    *(uint8_t*)0x7fff001fef75 = v13511;
    *(uint8_t*)0x7fff001fef74 = v13512;
    *(uint8_t*)0x7fff001fef73 = v13513;
    *(uint8_t*)0x7fff001fef72 = v13514;
    *(uint8_t*)0x7fff001fef71 = v13515;
    *(uint8_t*)0x7fff001fef6f = v13490;
    *(uint8_t*)0x7fff001fef6e = v13491;
    *(uint8_t*)0x7fff001fef6d = v13492;
    *(uint8_t*)0x7fff001fef6c = v13493;
    *(uint8_t*)0x7fff001fef6b = v13494;
    *(uint8_t*)0x7fff001fef6a = v13495;
    *(uint8_t*)0x7fff001fef69 = v13496;
    *(uint128_t*)0x7fff001fef68 = v14490;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417a4513: mov qword ptr [rax - 8], rdx
    *(uint8_t*)0x7fff001feff7 = t1104;
    *(uint8_t*)0x7fff001feff6 = t1105;
    *(uint8_t*)0x7fff001feff5 = t1106;
    *(uint8_t*)0x7fff001feff4 = t1107;
    *(uint8_t*)0x7fff001feff3 = t1108;
    *(uint8_t*)0x7fff001feff2 = t1109;
    *(uint8_t*)0x7fff001feff1 = t1110;
    *(uint64_t*)0x7fff001feff0 = v14628;

    // 0x1417a451b: mov qword ptr [rax - 0x10], 0xeac13b3
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0xe;
    *(uint8_t*)0x7fff001fefea = 0xac;
    *(uint8_t*)0x7fff001fefe9 = 0x13;
    *(uint64_t*)0x7fff001fefe8 = 0xeac13b3;

    // 0x1417a4523: mov qword ptr [rcx + 0x373f55], rdx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v14641;

    // 0x1417a452e: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x7f;
    *(uint8_t*)0x7fff001feeac = 0xff;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x1f;
    *(uint8_t*)0x7fff001feea9 = 0xef;
    *(uint64_t*)0x7fff001feea8 = v14665;

    // 0x1417a4536: mov qword ptr [r12 + 0x118], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xef;
    *(uint64_t*)0x7fff001fef20 = v14641;

    // 0x1417a4545: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x42;
    *(uint8_t*)0x7fff001fef99 = 0x5e;
    *(uint64_t*)0x7fff001fef98 = v14695;
```
