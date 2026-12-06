# Devirtualized pseudocode — chain driver_1403bc2fe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bc2fe` |
| seed | `0x55a831c17baa9f39` |
| insns_emulated | `4000` |
| expected_insns | `2055` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2582a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1492 |
| raw mem_writes | 6377 |
| stmts after lifting | 3317 |
| constant-only writes before fold | 1512 |
| constant-only writes after fold  | 1512 |
| byte-stores coalesced | 173 |
| stmts killed by DCE | 985 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.71 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x4ce0d5460625cee5
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2582c
```

## CSE common sub-expressions

```
    t1 = (v3556 + v3740)
    t2 = (v4326 * v3517)
    t3 = (v4338 & v4173)
    t4 = (v4360 & v4173)
    t5 = (v4334 >> 0x25)
    t6 = zext<?>(v4408)
    t7 = (v4409 << 0x25)
    t8 = (v4417 | v4368)
    t9 = (v4433 ^ v4431)
   t10 = (v4435 * v4431)
   t11 = (v4446 >> 0x3c)
   t12 = (v4455 >> 0x20)
   t13 = (v4457 >> (zext<64>(extract<7:0>(v4448)) & 0x3f))
   t14 = (v4473 ^ v4471)
   t15 = (v4475 * v4471)
   t16 = (v4486 >> 0x3c)
   t17 = (v4495 >> 0x20)
   t18 = (v4497 >> (zext<64>(extract<7:0>(v4488)) & 0x3f))
   t19 = (v4464 ^ v4442)
   t20 = (v4511 * v4431)
   t21 = (v4504 ^ v4482)
   t22 = (v4522 * v4471)
   t23 = (v4518 ^ v4529)
   t24 = (v4540 ^ v4533)
   t25 = (v4551 ^ v4549)
   t26 = (v4553 * v4549)
   t27 = (v4564 >> 0x3c)
   t28 = (v4573 >> 0x20)
   t29 = (v4575 >> (zext<64>(extract<7:0>(v4566)) & 0x3f))
   t30 = (v4582 ^ v4560)
   t31 = (v4589 * v4549)
   t32 = (v4596 ^ v4529)
   t33 = (v4618 ^ v4600)
   t34 = (v4634 | v4542)
   t35 = concat(0x0, ((v4641 == 1) ? 0x1 : 0x0))
   t36 = (v4647 ^ v4645)
   t37 = (v4649 * v4645)
   t38 = (v4660 >> 0x3c)
   t39 = (v4669 >> 0x20)
   t40 = (v4671 >> (zext<64>(extract<7:0>(v4662)) & 0x3f))
   t41 = (v4678 ^ v4656)
   t42 = (v4685 * v4645)
   t43 = (v4692 ^ v4529)
   t44 = (v4703 ^ v4696)
   t45 = concat(0x0, ((v4710 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4716)
   t47 = (v4307 * v4724)
   t48 = (v4770 + v4766)
   t49 = -(v4766)
   t50 = (v4792 + v4772)
   t51 = (v4705 | v4620)
   t52 = (v5312 | v4542)
   t53 = concat(0x0, ((v5340 == 0) ? 0x1 : 0x0))
   t54 = (v5381 * v4844)
   t55 = (v5392 - v5388)
   t56 = (v5410 + v5388)
   t57 = (v5426 + v5418)
   t58 = (v5428 + v5436)
   t59 = (v5448 + v5484)
   t60 = zext<?>(v5509)
   t61 = (v5507 >> 0x3e)
   t62 = zext<?>(v5582)
   t63 = (v5595 >> 0x1b)
   t64 = zext<?>(v5622)
   t65 = zext<?>(v5625)
   t66 = zext<?>(v5633)
   t67 = zext<?>(v5641)
   t68 = (v5649 >> 0x1c)
   t69 = zext<?>(v5667)
   t70 = zext<?>(v5670)
   t71 = zext<?>(v5722)
   t72 = zext<?>(v5746)
   t73 = (v5738 << 0x1c)
   t74 = (v5642 | v5754)
   t75 = (v5768 >> 0x37)
   t76 = (v5793 >> 0x38)
   t77 = concat(extract<63:8>(v5671), (((~(v5811) & ~(v5815)) == 1) ? 0x1 : 0x0))
   t78 = concat(0x0, (((~(v5811) & ~(v5815)) == 1) ? 0x1 : 0x0))
   t79 = concat(extract<63:8>(v5723), 0x0)
   t80 = concat(0x0, extract<7:0>(v5795))
   t81 = concat(0x0, (extract<7:0>(v5795) + (((~(v5811) & ~(v5815)) == 1) ? 0x1 : 0x0)))
   t82 = (v5931 & v5761)
   t83 = zext<?>(v5941)
   t84 = (v5942 << 0x38)
   t85 = (v5933 | v5944)
   t86 = (v6010 - v5958)
   t87 = (v6037 + v6029)
   t88 = (v6049 + v5958)
   t89 = (v4424 ^ v6477)
   t90 = (v6479 * v6477)
   t91 = (v6490 >> 0x3c)
   t92 = (v6499 >> 0x20)
   t93 = (v6501 >> (zext<64>(extract<7:0>(v6492)) & 0x3f))
   t94 = (v6508 ^ v6486)
   t95 = (v6527 * v6477)
   t96 = (v6542 ^ v6538)
   t97 = (v6544 * v6538)
   t98 = (v6555 >> 0x3c)
   t99 = (v6564 >> 0x20)
  t100 = (v6566 >> (zext<64>(extract<7:0>(v6557)) & 0x3f))
  t101 = (v6534 ^ v4529)
  t102 = (v6573 ^ v6551)
  t103 = (v6598 * v6538)
  t104 = (v6611 ^ v6609)
  t105 = (v6613 * v6609)
  t106 = (v6624 >> 0x3c)
  t107 = (v6633 >> 0x20)
  t108 = (v6635 >> (zext<64>(extract<7:0>(v6626)) & 0x3f))
  t109 = (v6642 ^ v6620)
  t110 = (v6649 * v6609)
  t111 = (v6656 ^ v6605)
  t112 = (v6667 ^ v6660)
  t113 = (v6689 ^ v6687)
  t114 = (v6691 * v6687)
  t115 = (v6702 >> 0x3c)
  t116 = (v6711 >> 0x20)
  t117 = (v6713 >> (zext<64>(extract<7:0>(v6704)) & 0x3f))
  t118 = (v6720 ^ v6698)
  t119 = (v6727 * v6687)
  t120 = (v6734 ^ v6605)
  t121 = (v6747 ^ v6745)
  t122 = (v6749 * v6745)
  t123 = (v6760 >> 0x3c)
  t124 = (v6769 >> 0x20)
  t125 = (v6771 >> (zext<64>(extract<7:0>(v6762)) & 0x3f))
  t126 = (v6785 ^ v6738)
  t127 = (v6778 ^ v6756)
  t128 = (v6805 * v6745)
  t129 = (v6812 ^ v6605)
  t130 = (v6823 ^ v6816)
  t131 = (v6580 - v6519)
  t132 = (v6866 + v6858)
  t133 = zext<?>(v6880)
  t134 = (v6868 * v6881)
  t135 = (v6905 | v6669)
  t136 = (v6907 | v6832)
  t137 = concat(0x0, ((v6926 == 1) ? 0x1 : 0x0))
  t138 = (v6540 ^ v6930)
  t139 = (v6932 * v6930)
  t140 = (v6943 >> 0x3c)
  t141 = (v6952 >> 0x20)
  t142 = (v6954 >> (zext<64>(extract<7:0>(v6945)) & 0x3f))
  t143 = (v6961 ^ v6939)
  t144 = (v6968 * v6930)
  t145 = (v6975 ^ v6605)
  t146 = (v6997 - v6519)
  t147 = (v6999 - v6888)
  t148 = (v7015 + v7007)
  t149 = zext<?>(v7108)
  t150 = (v7017 * v7109)
  t151 = (v6888 + v7127)
  t152 = (v6858 - v7131)
  t153 = (v7141 + v7133)
  t154 = (v7231 - v6888)
  t155 = (v7239 - v7127)
  t156 = (v7143 + v7255)
  t157 = (v7301 + v7293)
  t158 = (v7293 - v7311)
  t159 = (v7323 + v7315)
  t160 = (v7333 + v7131)
  t161 = (v7349 + v7311)
  t162 = (v7365 + v7357)
  t163 = (v7411 - v7413)
  t164 = zext<?>(v7435)
  t165 = zext<?>(v7442)
  t166 = (v7443 | v7109)
  t167 = (v7472 | v7452)
  t168 = (v7479 * v7415)
  t169 = (v7492 - v7486)
  t170 = (v7514 + v7413)
  t171 = (v7650 - v7657)
  t172 = (v7681 | v6787)
  t173 = (v7683 | v6669)
  t174 = concat(0x0, ((v7729 == 0) ? 0x1 : 0x0))
  t175 = concat(0x0, (0xd4 & ((v7729 == 0) ? 0x1 : 0x0)))
  t176 = zext<?>(v7787)
  t177 = zext<?>(v7790)
  t178 = concat(extract<63:8>(v7436), (v7434 | 0x1))
  t179 = concat(0x7fff001fee, (0x1 | (v7434 | 0x1)))
  t180 = zext<?>(v7822)
  t181 = zext<?>(v7825)
  t182 = zext<?>(v7835)
  t183 = (v7836 * v7694)
  t184 = (v7866 - v7868)
  t185 = -(v7909)
  t186 = (v7919 + v7909)
  t187 = (v7933 * v7941)
  t188 = (v7947 - v7943)
  t189 = (v7957 + v7949)
  t190 = (v7959 + v7255)
  t191 = (v8016 * v8024)
  t192 = (v8024 | v7941)
  t193 = (v8006 - v8026)
  t194 = (v8058 + v8050)
  t195 = (v8060 * v8041)
  t196 = (v8103 | v8083)
  t197 = (v8050 - v8068)
  t198 = (v8147 + v8139)
  t199 = -(v7923)
  t200 = (v8187 * v8172)
  t201 = (v7923 + v8195)
  t202 = (v8199 - v8195)
  t203 = (v8209 - v8195)
  t204 = (v8217 + v8241)
  t205 = (v8233 - v8241)
  t206 = (v8288 * v8290)
  t207 = (v8121 * v8290)
  t208 = (v8302 * v8296)
  t209 = (v8304 + v8292)
  t210 = (v8300 * v8290)
  t211 = (v8324 + v8316)
  t212 = (v8296 * v8339)
  t213 = (v8345 + v8331)
  t214 = (v8347 + v8341)
  t215 = (v8363 + v8308)
  t216 = -(v8386)
  t217 = (v8423 * v8128)
  t218 = (v8429 + v8425)
  t219 = (v8431 * v3530)
  t220 = (v8456 - v8454)
  t221 = (v8458 * v8172)
  t222 = (v8472 - v8454)
  t223 = (v8454 + v8466)
  t224 = (v8479 - v8466)
  t225 = (v8503 + v8495)
  t226 = (v8513 + v8487)
  t227 = (v8536 + v8290)
  t228 = (v8538 - v8550)
  t229 = (v8554 * v8043)
  t230 = (v8548 - v8550)
  t231 = (v8566 - v8562)
  t232 = (v8586 - v8550)
  t233 = (v8550 + v3719)
  t234 = (v8588 - v8562)
  t235 = (v8596 + v8562)
  t236 = (v8604 - v8582)
  t237 = (v8612 + v8582)
  t238 = (v8636 + v8628)
  t239 = (v8669 - v7943)
  t240 = (v8689 + v8687)
  t241 = (v7943 + v8699)
  t242 = (v8717 + v8709)
  t243 = (v8719 + v8727)
  t244 = (v8752 + v6979)
  t245 = (v8795 + v8787)
  t246 = (v8787 - v8805)
  t247 = (v8817 + v8809)
  t248 = (v8839 + v8026)
  t249 = (v8847 + v8068)
  t250 = (v8863 + v8805)
  t251 = (v8879 + v7390)
  t252 = (v8895 + v8887)
  t253 = (v8957 ^ v8955)
  t254 = concat(0x0, (((~(v8977) & ~(v8981)) == 1) ? 0x1 : 0x0))
  t255 = (v8997 - v8959)
  t256 = (v9007 + v8999)
  t257 = (v9009 * v8983)
  t258 = (v8959 + v8940)
  t259 = (v9021 + v9017)
  t260 = (v9039 ^ v9037)
  t261 = (v9041 * v9037)
  t262 = (v9052 >> 0x3c)
  t263 = (v9061 >> 0x20)
  t264 = (v9063 >> (zext<64>(extract<7:0>(v9054)) & 0x3f))
  t265 = (v9079 ^ v9077)
  t266 = (v9081 * v9077)
  t267 = (v9092 >> 0x3c)
  t268 = (v9101 >> 0x20)
  t269 = (v9103 >> (zext<64>(extract<7:0>(v9094)) & 0x3f))
  t270 = (v9070 ^ v9048)
  t271 = (v9117 * v9037)
  t272 = (v9110 ^ v9088)
  t273 = (v9128 * v9077)
  t274 = (v9124 ^ v9135)
  t275 = (v9146 ^ v9139)
  t276 = (v9168 ^ v9155)
  t277 = (v9170 * v9155)
  t278 = (v9181 >> 0x3c)
  t279 = (v9190 >> 0x20)
  t280 = (v9192 >> (zext<64>(extract<7:0>(v9183)) & 0x3f))
  t281 = (v9199 ^ v9177)
  t282 = zext<?>(v9213)
  t283 = zext<?>(v9216)
  t284 = (v9206 * v9155)
  t285 = (v9237 ^ v9135)
  t286 = (v9248 ^ v9241)
  t287 = (v9250 | v9148)
  t288 = concat(0x6a8e46d8eb4559, ((v9262 == 1) ? 0x1 : 0x0))
  t289 = (v9268 ^ v9266)
  t290 = (v9270 * v9266)
  t291 = (v9281 >> 0x3c)
  t292 = (v9290 >> 0x20)
  t293 = (v9292 >> (zext<64>(extract<7:0>(v9283)) & 0x3f))
  t294 = (v9299 ^ v9277)
  t295 = zext<?>(v9313)
  t296 = concat(extract<63:8>(v9314), ((((~(v8977) & ~(v8981)) == 1) ? 0x1 : 0x0) & ((v9262 == 1) ? 0x1 : 0x0)))
  t297 = (v9306 * v9266)
  t298 = (v9323 ^ v9135)
  t299 = concat(0x0, ((v9342 == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v9349)
  t301 = zext<?>(v9352)
  t302 = (v9353 | v9224)
  t303 = (v9389 * v9371)
  t304 = (v9395 + v9391)
  t305 = (v9397 * v8265)
  t306 = (v9517 ^ v8955)
  t307 = (v9534 - v9519)
  t308 = (v9544 + v9536)
  t309 = (v9546 * v8983)
  t310 = (v9519 + v9485)
  t311 = (v9558 + v9554)
  t312 = (v9578 ^ v8955)
  t313 = (v9526 - v9580)
  t314 = (v9595 + v9587)
  t315 = (v9597 * v8983)
  t316 = (v9580 + v9485)
  t317 = (v9620 + v9605)
  t318 = (v9636 ^ v8955)
  t319 = (v8989 - v9638)
  t320 = (v9653 + v9645)
  t321 = (v9655 * v8983)
  t322 = (v9638 + v8940)
  t323 = (v9667 + v9663)
  t324 = (v9694 ^ v8955)
  t325 = (v9716 + v9696)
  t326 = (v10135 ^ v10133)
  t327 = (v10137 * v10133)
  t328 = (v10148 >> 0x3c)
  t329 = (v10157 >> 0x20)
  t330 = (v10159 >> (zext<64>(extract<7:0>(v10150)) & 0x3f))
  t331 = (v10125 * v9217)
  t332 = (v10166 ^ v10144)
  t333 = (v10177 * v10133)
  t334 = (v10184 ^ v9135)
  t335 = (v10197 - v10173)
  t336 = (v10213 + v10205)
  t337 = (v10223 + v10173)
  t338 = (v10239 + v10231)
  t339 = (v10215 * v9353)
  t340 = (v10241 + v10249)
  t341 = zext<?>(v10272)
  t342 = concat(extract<63:8>(v10273), (extract<7:0>(v8955) ^ 0x85))
  t343 = concat(extract<63:8>(v10273), ((extract<7:0>(v8955) ^ 0x85) + 0xa0))
  t344 = (v10301 * v10309)
  t345 = (v10350 - v9487)
  t346 = (v10352 * v10309)
  t347 = (v10360 + v9487)
  t348 = (v10387 * v10309)
  t349 = zext<?>(v10422)
  t350 = zext<?>(v10430)
  t351 = zext<?>(v10454)
  t352 = (v10487 >> 0x1f)
  t353 = zext<?>(v10496)
  t354 = zext<?>(v10499)
  t355 = concat(0x0, (((~(v10516) & ~(v10520)) == 1) ? 0x1 : 0x0))
  t356 = concat(0x0, (((~(v10533) & ~(v10537)) == 1) ? 0x1 : 0x0))
  t357 = zext<?>(v10558)
  t358 = zext<?>(v10569)
  t359 = zext<?>(v10577)
  t360 = zext<?>(v10586)
  t361 = zext<?>(v10595)
  t362 = (v10587 << 0x1f)
  t363 = (v10420 >> 0x3e)
  t364 = concat(0x0, extract<7:0>(v10617))
  t365 = concat(0x0, (((~(v10642) & ~(v10646)) == 1) ? 0x1 : 0x0))
  t366 = zext<?>(v10650)
  t367 = concat(extract<63:8>(v10651), ((v10664 == 1) ? 0x1 : 0x0))
  t368 = concat(0x0, ((((~(v10516) & ~(v10520)) == 1) ? 0x1 : 0x0) & ((v10664 == 1) ? 0x1 : 0x0)))
  t369 = concat(0x0, (((((~(v10516) & ~(v10520)) == 1) ? 0x1 : 0x0) & ((v10664 == 1) ? 0x1 : 0x0)) | (((~(v10642) & ~(v10646)) == 1) ? 0x1 : 0x0)))
  t370 = concat(extract<63:8>(v10731), (((~(v10684) & ~(v10688)) == 1) ? 0x1 : 0x0))
  t371 = zext<?>(v10746)
  t372 = zext<?>(v10755)
  t373 = concat(extract<63:8>(v10756), ((v10769 == 1) ? 0x1 : 0x0))
  t374 = concat(0x0, (extract<7:0>(v10617) + (((((~(v10516) & ~(v10520)) == 1) ? 0x1 : 0x0) & ((v10664 == 1) ? 0x1 : 0x0)) | (((~(v10642) & ~(v10646)) == 1) ? 0x1 : 0x0))))
  t375 = concat(0x0, ((((~(v10533) & ~(v10537)) == 1) ? 0x1 : 0x0) & ((v10769 == 1) ? 0x1 : 0x0)))
  t376 = concat(0x0, (((((~(v10533) & ~(v10537)) == 1) ? 0x1 : 0x0) & ((v10769 == 1) ? 0x1 : 0x0)) | (((~(v10684) & ~(v10688)) == 1) ? 0x1 : 0x0)))
  t377 = concat(0x0, ((((((~(v10533) & ~(v10537)) == 1) ? 0x1 : 0x0) & ((v10769 == 1) ? 0x1 : 0x0)) | (((~(v10684) & ~(v10688)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10617)))
  t378 = concat(0x0, ((extract<7:0>(v10617) + (((((~(v10516) & ~(v10520)) == 1) ? 0x1 : 0x0) & ((v10664 == 1) ? 0x1 : 0x0)) | (((~(v10642) & ~(v10646)) == 1) ? 0x1 : 0x0))) - ((((((~(v10533) & ~(v10537)) == 1) ? 0x1 : 0x0) & ((v10769 == 1) ? 0x1 : 0x0)) | (((~(v10684) & ~(v10688)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10617))))
  t379 = (v10819 & v10610)
  t380 = zext<?>(v10829)
  t381 = (v10830 << 0x3e)
  t382 = (v10821 | v10832)
  t383 = (v10846 - v10839)
  t384 = (v10848 * v10856)
  t385 = (v10858 + v10839)
  t386 = (v10898 * v10856)
  t387 = (v10929 ^ v8955)
  t388 = (v10938 + v10931)
  t389 = (v10959 + v10188)
  t390 = (v10961 * v9353)
  t391 = (v10973 + v10975)
  t392 = (v10985 + v10977)
  t393 = (v10987 + v10969)
  t394 = (v11014 * v9371)
  t395 = (v11016 + v10975)
  t396 = (v11028 + v11020)
  t397 = (v11030 + v10692)
  t398 = (v11212 * v11210)
  t399 = (v11218 >> 0x20)
  t400 = (v11227 >> 0x3c)
  t401 = (v11220 >> (zext<64>(extract<7:0>(v11229)) & 0x3f))
  t402 = (v11236 ^ v11214)
  t403 = (v11245 * v11210)
  t404 = (v11252 ^ v11206)
  t405 = (v11208 << 0x30)
  t406 = (v11263 | v11102)
  t407 = (v11277 * v11256)
  t408 = -(v11279)
  t409 = (v11295 * v11256)
  t410 = (v11301 ^ v11206)
  t411 = (v11303 ^ v11297)
  t412 = (v11317 * v11256)
  t413 = (v11323 - v11319)
  t414 = extract<63:56>(v2048)
  t415 = extract<55:48>(v2048)
  t416 = extract<47:40>(v2048)
  t417 = extract<39:32>(v2048)
  t418 = extract<31:24>(v2048)
  t419 = extract<23:16>(v2048)
  t420 = extract<15:8>(v2048)
  t421 = extract<63:56>(v2050)
  t422 = extract<55:48>(v2050)
  t423 = extract<47:40>(v2050)
  t424 = extract<39:32>(v2050)
  t425 = extract<31:24>(v2050)
  t426 = extract<23:16>(v2050)
  t427 = extract<15:8>(v2050)
  t428 = extract<63:56>(v2054)
  t429 = extract<55:48>(v2054)
  t430 = extract<47:40>(v2054)
  t431 = extract<39:32>(v2054)
  t432 = extract<31:24>(v2054)
  t433 = extract<23:16>(v2054)
  t434 = extract<15:8>(v2054)
  t435 = extract<63:56>(v2058)
  t436 = extract<55:48>(v2058)
  t437 = extract<47:40>(v2058)
  t438 = extract<39:32>(v2058)
  t439 = extract<31:24>(v2058)
  t440 = extract<23:16>(v2058)
  t441 = extract<15:8>(v2058)
  t442 = extract<63:56>(v2056)
  t443 = extract<55:48>(v2056)
  t444 = extract<47:40>(v2056)
  t445 = extract<39:32>(v2056)
  t446 = extract<31:24>(v2056)
  t447 = extract<23:16>(v2056)
  t448 = extract<15:8>(v2056)
  t449 = extract<63:56>(v2051)
  t450 = extract<55:48>(v2051)
  t451 = extract<47:40>(v2051)
  t452 = extract<39:32>(v2051)
  t453 = extract<31:24>(v2051)
  t454 = extract<23:16>(v2051)
  t455 = extract<15:8>(v2051)
  t456 = extract<63:56>(v2053)
  t457 = extract<55:48>(v2053)
  t458 = extract<47:40>(v2053)
  t459 = extract<39:32>(v2053)
  t460 = extract<31:24>(v2053)
  t461 = extract<23:16>(v2053)
  t462 = extract<15:8>(v2053)
  t463 = extract<63:56>(v2055)
  t464 = extract<55:48>(v2055)
  t465 = extract<47:40>(v2055)
  t466 = extract<39:32>(v2055)
  t467 = extract<31:24>(v2055)
  t468 = extract<23:16>(v2055)
  t469 = extract<15:8>(v2055)
  t470 = extract<63:56>(v2057)
  t471 = extract<55:48>(v2057)
  t472 = extract<47:40>(v2057)
  t473 = extract<39:32>(v2057)
  t474 = extract<31:24>(v2057)
  t475 = extract<23:16>(v2057)
  t476 = extract<15:8>(v2057)
  t477 = extract<63:56>(v2403)
  t478 = extract<55:48>(v2403)
  t479 = extract<47:40>(v2403)
  t480 = extract<39:32>(v2403)
  t481 = extract<31:24>(v2403)
  t482 = extract<23:16>(v2403)
  t483 = extract<15:8>(v2403)
  t484 = extract<63:56>(v2059)
  t485 = extract<55:48>(v2059)
  t486 = extract<47:40>(v2059)
  t487 = extract<39:32>(v2059)
  t488 = extract<31:24>(v2059)
  t489 = extract<23:16>(v2059)
  t490 = extract<15:8>(v2059)
  t491 = extract<63:56>(v2049)
  t492 = extract<55:48>(v2049)
  t493 = extract<47:40>(v2049)
  t494 = extract<39:32>(v2049)
  t495 = extract<31:24>(v2049)
  t496 = extract<23:16>(v2049)
  t497 = extract<15:8>(v2049)
  t498 = extract<63:56>(v3426)
  t499 = extract<55:48>(v3426)
  t500 = extract<47:40>(v3426)
  t501 = extract<39:32>(v3426)
  t502 = extract<31:24>(v3426)
  t503 = extract<23:16>(v3426)
  t504 = extract<15:8>(v3426)
  t505 = extract<63:56>(v3439)
  t506 = extract<55:48>(v3439)
  t507 = extract<47:40>(v3439)
  t508 = extract<39:32>(v3439)
  t509 = extract<31:24>(v3439)
  t510 = extract<23:16>(v3439)
  t511 = extract<15:8>(v3439)
  t512 = extract<63:56>(v3465)
  t513 = extract<55:48>(v3465)
  t514 = extract<47:40>(v3465)
  t515 = extract<39:32>(v3465)
  t516 = extract<31:24>(v3465)
  t517 = extract<23:16>(v3465)
  t518 = extract<15:8>(v3465)
  t519 = extract<63:56>(v3491)
  t520 = extract<55:48>(v3491)
  t521 = extract<47:40>(v3491)
  t522 = extract<39:32>(v3491)
  t523 = extract<31:24>(v3491)
  t524 = extract<23:16>(v3491)
  t525 = extract<15:8>(v3491)
  t526 = extract<63:56>(v3504)
  t527 = extract<55:48>(v3504)
  t528 = extract<47:40>(v3504)
  t529 = extract<39:32>(v3504)
  t530 = extract<31:24>(v3504)
  t531 = extract<23:16>(v3504)
  t532 = extract<15:8>(v3504)
  t533 = extract<63:56>(v3517)
  t534 = extract<55:48>(v3517)
  t535 = extract<47:40>(v3517)
  t536 = extract<39:32>(v3517)
  t537 = extract<31:24>(v3517)
  t538 = extract<23:16>(v3517)
  t539 = extract<15:8>(v3517)
  t540 = extract<63:56>(v3530)
  t541 = extract<55:48>(v3530)
  t542 = extract<47:40>(v3530)
  t543 = extract<39:32>(v3530)
  t544 = extract<31:24>(v3530)
  t545 = extract<23:16>(v3530)
  t546 = extract<15:8>(v3530)
  t547 = extract<63:56>(v3543)
  t548 = extract<55:48>(v3543)
  t549 = extract<47:40>(v3543)
  t550 = extract<39:32>(v3543)
  t551 = extract<31:24>(v3543)
  t552 = extract<23:16>(v3543)
  t553 = extract<15:8>(v3543)
  t554 = extract<63:56>(v3759)
  t555 = extract<55:48>(v3759)
  t556 = extract<47:40>(v3759)
  t557 = extract<39:32>(v3759)
  t558 = extract<31:24>(v3759)
  t559 = extract<23:16>(v3759)
  t560 = extract<15:8>(v3759)
  t561 = extract<31:0>(v4393)
  t562 = extract<63:56>(v4529)
  t563 = extract<55:48>(v4529)
  t564 = extract<47:40>(v4529)
  t565 = extract<39:32>(v4529)
  t566 = extract<31:24>(v4529)
  t567 = extract<23:16>(v4529)
  t568 = extract<15:8>(v4529)
  t569 = (extract<31:0>(v4714) & extract<31:0>(v4643))
  t570 = extract<63:56>(v4717)
  t571 = extract<55:48>(v4717)
  t572 = extract<47:40>(v4717)
  t573 = extract<39:32>(v4717)
  t574 = extract<31:24>(v4716)
  t575 = extract<23:16>(v4716)
  t576 = extract<15:8>(v4716)
  t577 = extract<63:56>(v5488)
  t578 = extract<55:48>(v5488)
  t579 = extract<47:40>(v5488)
  t580 = extract<39:32>(v5488)
  t581 = extract<31:24>(v5488)
  t582 = extract<23:16>(v5488)
  t583 = extract<15:8>(v5488)
  t584 = extract<31:0>(v5507)
  t585 = extract<31:0>(v5565)
  t586 = (v5622 & 0xfffffff)
  t587 = (v5582 & 0xfffffff)
  t588 = extract<31:0>(v5651)
  t589 = (extract<31:0>(v5651) & 0xfffffff)
  t590 = (v5667 & 0xfffffff)
  t591 = (0xfffffff & v5667)
  t592 = (v5670 - v5722)
  t593 = (extract<7:0>(v5795) + (((~(v5811) & ~(v5815)) == 1) ? 0x1 : 0x0))
  t594 = zext<?>(v5940)
  t595 = extract<63:56>(v5958)
  t596 = extract<55:48>(v5958)
  t597 = extract<47:40>(v5958)
  t598 = extract<39:32>(v5958)
  t599 = extract<31:24>(v5958)
  t600 = extract<23:16>(v5958)
  t601 = extract<15:8>(v5958)
  t602 = extract<63:56>(v6053)
  t603 = extract<55:48>(v6053)
  t604 = extract<47:40>(v6053)
  t605 = extract<39:32>(v6053)
  t606 = extract<31:24>(v6053)
  t607 = extract<23:16>(v6053)
  t608 = extract<15:8>(v6053)
  t609 = extract<63:56>(v6580)
  t610 = extract<55:48>(v6580)
  t611 = extract<47:40>(v6580)
  t612 = extract<39:32>(v6580)
  t613 = extract<31:24>(v6580)
  t614 = extract<23:16>(v6580)
  t615 = extract<15:8>(v6580)
  t616 = extract<63:56>(v6669)
  t617 = extract<55:48>(v6669)
  t618 = extract<47:40>(v6669)
  t619 = extract<39:32>(v6669)
  t620 = extract<31:24>(v6669)
  t621 = extract<23:16>(v6669)
  t622 = extract<15:8>(v6669)
  t623 = extract<63:56>(v6787)
  t624 = extract<55:48>(v6787)
  t625 = extract<47:40>(v6787)
  t626 = extract<39:32>(v6787)
  t627 = extract<31:24>(v6787)
  t628 = extract<23:16>(v6787)
  t629 = extract<15:8>(v6787)
  t630 = extract<63:56>(v6825)
  t631 = extract<55:48>(v6825)
  t632 = extract<47:40>(v6825)
  t633 = extract<39:32>(v6825)
  t634 = extract<31:24>(v6825)
  t635 = extract<23:16>(v6825)
  t636 = extract<15:8>(v6825)
  t637 = (v4716 & 0x1)
  t638 = extract<63:56>(v6881)
  t639 = extract<55:48>(v6881)
  t640 = extract<47:40>(v6881)
  t641 = extract<39:32>(v6881)
  t642 = extract<31:24>(v6880)
  t643 = extract<23:16>(v6880)
  t644 = extract<15:8>(v6880)
  t645 = extract<63:56>(v6979)
  t646 = extract<55:48>(v6979)
  t647 = extract<47:40>(v6979)
  t648 = extract<39:32>(v6979)
  t649 = extract<31:24>(v6979)
  t650 = extract<23:16>(v6979)
  t651 = extract<15:8>(v6979)
  t652 = (extract<31:0>(v6928) & 0x1)
  t653 = extract<63:56>(v7109)
  t654 = extract<55:48>(v7109)
  t655 = extract<47:40>(v7109)
  t656 = extract<39:32>(v7109)
  t657 = extract<31:24>(v7108)
  t658 = extract<23:16>(v7108)
  t659 = extract<15:8>(v7108)
  t660 = extract<63:56>(v7390)
  t661 = extract<55:48>(v7390)
  t662 = extract<47:40>(v7390)
  t663 = extract<39:32>(v7390)
  t664 = extract<31:24>(v7390)
  t665 = extract<23:16>(v7390)
  t666 = extract<15:8>(v7390)
  t667 = ((v5340 == 0) ? 0x1 : 0x0)
  t668 = zext<?>(v7434)
  t669 = (0x1 & v7435)
  t670 = extract<63:56>(v7522)
  t671 = extract<55:48>(v7522)
  t672 = extract<47:40>(v7522)
  t673 = extract<39:32>(v7522)
  t674 = extract<31:24>(v7522)
  t675 = extract<23:16>(v7522)
  t676 = extract<15:8>(v7522)
  t677 = extract<63:56>(v7398)
  t678 = extract<55:48>(v7398)
  t679 = extract<47:40>(v7398)
  t680 = extract<39:32>(v7398)
  t681 = extract<31:24>(v7398)
  t682 = extract<23:16>(v7398)
  t683 = extract<15:8>(v7398)
  t684 = extract<63:56>(v7744)
  t685 = extract<55:48>(v7744)
  t686 = extract<47:40>(v7744)
  t687 = extract<39:32>(v7744)
  t688 = extract<31:24>(v7744)
  t689 = extract<23:16>(v7744)
  t690 = extract<15:8>(v7744)
  t691 = extract<63:56>(v7679)
  t692 = extract<55:48>(v7679)
  t693 = extract<47:40>(v7679)
  t694 = extract<39:32>(v7679)
  t695 = extract<31:24>(v7679)
  t696 = extract<23:16>(v7679)
  t697 = extract<15:8>(v7679)
  t698 = (0xd4 & ((v7729 == 0) ? 0x1 : 0x0))
  t699 = zext<?>(v7786)
  t700 = (v7787 & v7435)
  t701 = (0x1 | (v7434 | 0x1))
  t702 = zext<?>(v7821)
  t703 = (v7822 & v7790)
  t704 = (v7825 | 0x1)
  t705 = extract<63:56>(v7847)
  t706 = extract<55:48>(v7847)
  t707 = extract<47:40>(v7847)
  t708 = extract<39:32>(v7847)
  t709 = extract<31:24>(v7847)
  t710 = extract<23:16>(v7847)
  t711 = extract<15:8>(v7847)
  t712 = extract<63:56>(v7884)
  t713 = extract<55:48>(v7884)
  t714 = extract<47:40>(v7884)
  t715 = extract<39:32>(v7884)
  t716 = extract<31:24>(v7884)
  t717 = extract<23:16>(v7884)
  t718 = extract<15:8>(v7884)
  t719 = extract<63:56>(v8026)
  t720 = extract<55:48>(v8026)
  t721 = extract<47:40>(v8026)
  t722 = extract<39:32>(v8026)
  t723 = extract<31:24>(v8026)
  t724 = extract<23:16>(v8026)
  t725 = extract<15:8>(v8026)
  t726 = extract<63:56>(v8068)
  t727 = extract<55:48>(v8068)
  t728 = extract<47:40>(v8068)
  t729 = extract<39:32>(v8068)
  t730 = extract<31:24>(v8068)
  t731 = extract<23:16>(v8068)
  t732 = extract<15:8>(v8068)
  t733 = extract<63:56>(v8265)
  t734 = extract<55:48>(v8265)
  t735 = extract<47:40>(v8265)
  t736 = extract<39:32>(v8265)
  t737 = extract<31:24>(v8265)
  t738 = extract<23:16>(v8265)
  t739 = extract<15:8>(v8265)
  t740 = extract<63:56>(v8367)
  t741 = extract<55:48>(v8367)
  t742 = extract<47:40>(v8367)
  t743 = extract<39:32>(v8367)
  t744 = extract<31:24>(v8367)
  t745 = extract<23:16>(v8367)
  t746 = extract<15:8>(v8367)
  t747 = extract<63:56>(v8404)
  t748 = extract<55:48>(v8404)
  t749 = extract<47:40>(v8404)
  t750 = extract<39:32>(v8404)
  t751 = extract<31:24>(v8404)
  t752 = extract<23:16>(v8404)
  t753 = extract<15:8>(v8404)
  t754 = extract<63:56>(v8439)
  t755 = extract<55:48>(v8439)
  t756 = extract<47:40>(v8439)
  t757 = extract<39:32>(v8439)
  t758 = extract<31:24>(v8439)
  t759 = extract<23:16>(v8439)
  t760 = extract<15:8>(v8439)
  t761 = extract<63:56>(v8517)
  t762 = extract<55:48>(v8517)
  t763 = extract<47:40>(v8517)
  t764 = extract<39:32>(v8517)
  t765 = extract<31:24>(v8517)
  t766 = extract<23:16>(v8517)
  t767 = extract<15:8>(v8517)
  t768 = extract<63:56>(v8650)
  t769 = extract<55:48>(v8650)
  t770 = extract<47:40>(v8650)
  t771 = extract<39:32>(v8650)
  t772 = extract<31:24>(v8650)
  t773 = extract<23:16>(v8650)
  t774 = extract<15:8>(v8650)
  t775 = extract<63:56>(v8731)
  t776 = extract<55:48>(v8731)
  t777 = extract<47:40>(v8731)
  t778 = extract<39:32>(v8731)
  t779 = extract<31:24>(v8731)
  t780 = extract<23:16>(v8731)
  t781 = extract<15:8>(v8731)
  t782 = extract<63:56>(v8760)
  t783 = extract<55:48>(v8760)
  t784 = extract<47:40>(v8760)
  t785 = extract<39:32>(v8760)
  t786 = extract<31:24>(v8760)
  t787 = extract<23:16>(v8760)
  t788 = extract<15:8>(v8760)
  t789 = extract<63:56>(v8913)
  t790 = extract<55:48>(v8913)
  t791 = extract<47:40>(v8913)
  t792 = extract<39:32>(v8913)
  t793 = extract<31:24>(v8913)
  t794 = extract<23:16>(v8913)
  t795 = extract<15:8>(v8913)
  t796 = (v8955 - v8966)
  t797 = extract<63:56>(v8953)
  t798 = extract<55:48>(v8953)
  t799 = extract<47:40>(v8953)
  t800 = extract<39:32>(v8953)
  t801 = extract<31:24>(v8953)
  t802 = extract<23:16>(v8953)
  t803 = extract<15:8>(v8953)
  t804 = extract<31:0>(v8955)
  t805 = (v9213 & extract<31:0>(v8983))
  t806 = extract<63:56>(v9217)
  t807 = extract<55:48>(v9217)
  t808 = extract<47:40>(v9217)
  t809 = extract<39:32>(v9217)
  t810 = extract<31:24>(v9216)
  t811 = extract<23:16>(v9216)
  t812 = extract<15:8>(v9216)
  t813 = extract<31:0>(v8983)
  t814 = (v9327 - v9334)
  t815 = ((((~(v8977) & ~(v8981)) == 1) ? 0x1 : 0x0) & ((v9262 == 1) ? 0x1 : 0x0))
  t816 = zext<?>(v9348)
  t817 = (extract<31:0>(v9346) & v9349)
  t818 = extract<63:56>(v9353)
  t819 = extract<55:48>(v9353)
  t820 = extract<47:40>(v9353)
  t821 = extract<39:32>(v9353)
  t822 = extract<31:24>(v9352)
  t823 = extract<23:16>(v9352)
  t824 = extract<15:8>(v9352)
  t825 = extract<63:56>(v9371)
  t826 = extract<55:48>(v9371)
  t827 = extract<47:40>(v9371)
  t828 = extract<39:32>(v9371)
  t829 = extract<31:24>(v9371)
  t830 = extract<23:16>(v9371)
  t831 = extract<15:8>(v9371)
  t832 = extract<63:56>(v9405)
  t833 = extract<55:48>(v9405)
  t834 = extract<47:40>(v9405)
  t835 = extract<39:32>(v9405)
  t836 = extract<31:24>(v9405)
  t837 = extract<23:16>(v9405)
  t838 = extract<15:8>(v9405)
  t839 = extract<63:56>(v9420)
  t840 = extract<55:48>(v9420)
  t841 = extract<47:40>(v9420)
  t842 = extract<39:32>(v9420)
  t843 = extract<31:24>(v9420)
  t844 = extract<23:16>(v9420)
  t845 = extract<15:8>(v9420)
  t846 = extract<63:56>(v9433)
  t847 = extract<55:48>(v9433)
  t848 = extract<47:40>(v9433)
  t849 = extract<39:32>(v9433)
  t850 = extract<31:24>(v9433)
  t851 = extract<23:16>(v9433)
  t852 = extract<15:8>(v9433)
  t853 = extract<63:56>(v9446)
  t854 = extract<55:48>(v9446)
  t855 = extract<47:40>(v9446)
  t856 = extract<39:32>(v9446)
  t857 = extract<31:24>(v9446)
  t858 = extract<23:16>(v9446)
  t859 = extract<15:8>(v9446)
  t860 = extract<63:56>(v9459)
  t861 = extract<55:48>(v9459)
  t862 = extract<47:40>(v9459)
  t863 = extract<39:32>(v9459)
  t864 = extract<31:24>(v9459)
  t865 = extract<23:16>(v9459)
  t866 = extract<15:8>(v9459)
  t867 = extract<63:56>(v9472)
  t868 = extract<55:48>(v9472)
  t869 = extract<47:40>(v9472)
  t870 = extract<39:32>(v9472)
  t871 = extract<31:24>(v9472)
  t872 = extract<23:16>(v9472)
  t873 = extract<15:8>(v9472)
  t874 = extract<63:56>(v9489)
  t875 = extract<55:48>(v9489)
  t876 = extract<47:40>(v9489)
  t877 = extract<39:32>(v9489)
  t878 = extract<31:24>(v9489)
  t879 = extract<23:16>(v9489)
  t880 = extract<15:8>(v9489)
  t881 = extract<63:56>(v9675)
  t882 = extract<55:48>(v9675)
  t883 = extract<47:40>(v9675)
  t884 = extract<39:32>(v9675)
  t885 = extract<31:24>(v9675)
  t886 = extract<23:16>(v9675)
  t887 = extract<15:8>(v9675)
  t888 = extract<63:56>(v8955)
  t889 = extract<55:48>(v8955)
  t890 = extract<47:40>(v8955)
  t891 = extract<39:32>(v8955)
  t892 = extract<31:24>(v8955)
  t893 = extract<23:16>(v8955)
  t894 = extract<15:8>(v8955)
  t895 = extract<63:56>(v9724)
  t896 = extract<55:48>(v9724)
  t897 = extract<47:40>(v9724)
  t898 = extract<39:32>(v9724)
  t899 = extract<31:24>(v9724)
  t900 = extract<23:16>(v9724)
  t901 = extract<15:8>(v9724)
  t902 = extract<63:56>(v10253)
  t903 = extract<55:48>(v10253)
  t904 = extract<47:40>(v10253)
  t905 = extract<39:32>(v10253)
  t906 = extract<31:24>(v10253)
  t907 = extract<23:16>(v10253)
  t908 = extract<15:8>(v10253)
  t909 = extract<63:56>(v10309)
  t910 = extract<55:48>(v10309)
  t911 = extract<47:40>(v10309)
  t912 = extract<39:32>(v10309)
  t913 = extract<31:24>(v10309)
  t914 = extract<23:16>(v10309)
  t915 = extract<15:8>(v10309)
  t916 = extract<63:56>(v10331)
  t917 = extract<55:48>(v10331)
  t918 = extract<47:40>(v10331)
  t919 = extract<39:32>(v10331)
  t920 = extract<31:24>(v10331)
  t921 = extract<23:16>(v10331)
  t922 = extract<15:8>(v10331)
  t923 = extract<63:56>(v10364)
  t924 = extract<55:48>(v10364)
  t925 = extract<47:40>(v10364)
  t926 = extract<39:32>(v10364)
  t927 = extract<31:24>(v10364)
  t928 = extract<23:16>(v10364)
  t929 = extract<15:8>(v10364)
  t930 = extract<63:56>(v10399)
  t931 = extract<55:48>(v10399)
  t932 = extract<47:40>(v10399)
  t933 = extract<39:32>(v10399)
  t934 = extract<31:24>(v10399)
  t935 = extract<23:16>(v10399)
  t936 = extract<15:8>(v10399)
  t937 = extract<31:0>(v10420)
  t938 = (v10430 & 0x7fffffff)
  t939 = extract<31:0>(v10489)
  t940 = -(v10454)
  t941 = extract<63:56>(v10545)
  t942 = extract<55:48>(v10545)
  t943 = extract<47:40>(v10545)
  t944 = extract<39:32>(v10545)
  t945 = extract<31:24>(v10545)
  t946 = extract<23:16>(v10545)
  t947 = extract<15:8>(v10545)
  t948 = (v10496 + extract<31:0>(v10522))
  t949 = (v10558 & 0x7fffffff)
  t950 = (v10558 - v10499)
  t951 = (v10577 - extract<31:0>(v10539))
  t952 = (0x7fffffff & v10586)
  t953 = -(v10569)
  t954 = (extract<31:0>(v10489) + extract<31:0>(v10522))
  t955 = (v10650 & 0x7fffffff)
  t956 = (v10595 - v10569)
  t957 = extract<63:56>(v10692)
  t958 = extract<55:48>(v10692)
  t959 = extract<47:40>(v10692)
  t960 = extract<39:32>(v10692)
  t961 = extract<31:24>(v10692)
  t962 = extract<23:16>(v10692)
  t963 = extract<15:8>(v10692)
  t964 = extract<63:56>(v10705)
  t965 = extract<55:48>(v10705)
  t966 = extract<47:40>(v10705)
  t967 = extract<39:32>(v10705)
  t968 = extract<31:24>(v10705)
  t969 = extract<23:16>(v10705)
  t970 = extract<15:8>(v10705)
  t971 = extract<63:56>(v10718)
  t972 = extract<55:48>(v10718)
  t973 = extract<47:40>(v10718)
  t974 = extract<39:32>(v10718)
  t975 = extract<31:24>(v10718)
  t976 = extract<23:16>(v10718)
  t977 = extract<15:8>(v10718)
  t978 = extract<63:56>(v10731)
  t979 = extract<55:48>(v10731)
  t980 = extract<47:40>(v10731)
  t981 = extract<39:32>(v10731)
  t982 = extract<31:24>(v10731)
  t983 = extract<23:16>(v10731)
  t984 = extract<15:8>(v10731)
  t985 = (v10499 + extract<31:0>(v10539))
  t986 = -(v10746)
  t987 = (v10755 & 0x7fffffff)
  t988 = ((extract<7:0>(v10617) + (((((~(v10516) & ~(v10520)) == 1) ? 0x1 : 0x0) & ((v10664 == 1) ? 0x1 : 0x0)) | (((~(v10642) & ~(v10646)) == 1) ? 0x1 : 0x0))) - ((((((~(v10533) & ~(v10537)) == 1) ? 0x1 : 0x0) & ((v10769 == 1) ? 0x1 : 0x0)) | (((~(v10684) & ~(v10688)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10617)))
  t989 = zext<?>(v10828)
  t990 = extract<63:56>(v10862)
  t991 = extract<55:48>(v10862)
  t992 = extract<47:40>(v10862)
  t993 = extract<39:32>(v10862)
  t994 = extract<31:24>(v10862)
  t995 = extract<23:16>(v10862)
  t996 = extract<15:8>(v10862)
  t997 = extract<63:56>(v10881)
  t998 = extract<55:48>(v10881)
  t999 = extract<47:40>(v10881)
  t1000 = extract<39:32>(v10881)
  t1001 = extract<31:24>(v10881)
  t1002 = extract<23:16>(v10881)
  t1003 = extract<15:8>(v10881)
  t1004 = extract<63:56>(v10910)
  t1005 = extract<55:48>(v10910)
  t1006 = extract<47:40>(v10910)
  t1007 = extract<39:32>(v10910)
  t1008 = extract<31:24>(v10910)
  t1009 = extract<23:16>(v10910)
  t1010 = extract<15:8>(v10910)
  t1011 = extract<63:56>(v10940)
  t1012 = extract<55:48>(v10940)
  t1013 = extract<47:40>(v10940)
  t1014 = extract<39:32>(v10940)
  t1015 = extract<31:24>(v10940)
  t1016 = extract<23:16>(v10940)
  t1017 = extract<15:8>(v10940)
  t1018 = extract<63:56>(v10995)
  t1019 = extract<55:48>(v10995)
  t1020 = extract<47:40>(v10995)
  t1021 = extract<39:32>(v10995)
  t1022 = extract<31:24>(v10995)
  t1023 = extract<23:16>(v10995)
  t1024 = extract<15:8>(v10995)
  t1025 = extract<63:56>(v11084)
  t1026 = extract<55:48>(v11084)
  t1027 = extract<47:40>(v11084)
  t1028 = extract<39:32>(v11084)
  t1029 = extract<31:24>(v11084)
  t1030 = extract<23:16>(v11084)
  t1031 = extract<15:8>(v11084)
  t1032 = extract<63:56>(v11092)
  t1033 = extract<55:48>(v11092)
  t1034 = extract<47:40>(v11092)
  t1035 = extract<39:32>(v11092)
  t1036 = extract<31:24>(v11092)
  t1037 = extract<23:16>(v11092)
  t1038 = extract<15:8>(v11092)
  t1039 = extract<63:56>(v11124)
  t1040 = extract<55:48>(v11124)
  t1041 = extract<47:40>(v11124)
  t1042 = extract<39:32>(v11124)
  t1043 = extract<31:24>(v11124)
  t1044 = extract<23:16>(v11124)
  t1045 = extract<15:8>(v11124)
  t1046 = extract<63:56>(v11122)
  t1047 = extract<55:48>(v11122)
  t1048 = extract<47:40>(v11122)
  t1049 = extract<39:32>(v11122)
  t1050 = extract<31:24>(v11122)
  t1051 = extract<23:16>(v11122)
  t1052 = extract<15:8>(v11122)
  t1053 = extract<7:0>(v11270)
  t1054 = (0x2 * extract<7:0>(v11270))
  t1055 = (0x3 * extract<7:0>(v11270))
  t1056 = (0x4 * extract<7:0>(v11270))
  t1057 = (0x5 * extract<7:0>(v11270))
  t1058 = (0x6 * extract<7:0>(v11270))
  t1059 = (0x7 * extract<7:0>(v11270))
  t1060 = (0x8 * extract<7:0>(v11270))
  t1061 = (0x9 * extract<7:0>(v11270))
  t1062 = (0xa * extract<7:0>(v11270))
  t1063 = (0xb * extract<7:0>(v11270))
  t1064 = (0xc * extract<7:0>(v11270))
  t1065 = (0xd * extract<7:0>(v11270))
  t1066 = (0xe * extract<7:0>(v11270))
  t1067 = (0xf * extract<7:0>(v11270))
  t1068 = (0x10 * extract<7:0>(v11270))
  t1069 = (0x11 * extract<7:0>(v11270))
  t1070 = (0x12 * extract<7:0>(v11270))
  t1071 = (0x13 * extract<7:0>(v11270))
  t1072 = (0x14 * extract<7:0>(v11270))
  t1073 = (0x15 * extract<7:0>(v11270))
  t1074 = (0x16 * extract<7:0>(v11270))
  t1075 = (0x17 * extract<7:0>(v11270))
  t1076 = (0x18 * extract<7:0>(v11270))
  t1077 = (0x19 * extract<7:0>(v11270))
  t1078 = (0x1a * extract<7:0>(v11270))
  t1079 = (0x1b * extract<7:0>(v11270))
  t1080 = (0x1c * extract<7:0>(v11270))
  t1081 = (0x1d * extract<7:0>(v11270))
  t1082 = (0x1e * extract<7:0>(v11270))
  t1083 = (0x1f * extract<7:0>(v11270))
  t1084 = (0x20 * extract<7:0>(v11270))
  t1085 = (0x21 * extract<7:0>(v11270))
  t1086 = (0x22 * extract<7:0>(v11270))
  t1087 = (0x23 * extract<7:0>(v11270))
  t1088 = (0x24 * extract<7:0>(v11270))
  t1089 = (0x25 * extract<7:0>(v11270))
  t1090 = (0x26 * extract<7:0>(v11270))
  t1091 = (0x27 * extract<7:0>(v11270))
  t1092 = (0x28 * extract<7:0>(v11270))
  t1093 = (0x29 * extract<7:0>(v11270))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422e4bb9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406e6939: mov rbp, rsp
    rbp = v2770;

    // 0x1406e6943: mov r13, r12
    r13 = v2673;

    // 0x1406e6946: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1406e694e: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1406e6956: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1406e698c: mov r11, r15
    r11 = v2794;

    // 0x1406e69bd: mov rdi, r14
    rdi = v2796;

    // 0x1406e69c0: xor rdi, rsi
    rdi = v2894;

    // 0x1406e69c7: mov rcx, rdi
    rcx = v2905;

    // 0x1406e69ce: mov rax, rdi
    rax = v2905;

    // 0x1406e69e2: mov r9, r14
    r9 = v2796;

    // 0x1406e69e5: xor r9, r8
    r9 = v2934;

    // 0x1406e69ec: mov rcx, r9
    rcx = v2945;

    // 0x1406e69f3: mov r10, r9
    r10 = v2945;

    // 0x1406e6a12: mov rcx, rbx
    rcx = v2844;

    // 0x1406e6a1f: mov rsi, r10
    rsi = v2994;

    // 0x1406e6a45: mov r9, r14
    r9 = v2796;

    // 0x1406e6a48: xor r9, rax
    r9 = v3044;

    // 0x1406e6a4f: mov rcx, r9
    rcx = v3066;

    // 0x1406e6a56: mov r10, r9
    r10 = v3066;

    // 0x1406e6a8f: mov r10, r14
    r10 = v2796;

    // 0x1406e6a92: xor r10, r9
    r10 = v3140;

    // 0x1406e6a99: mov rcx, r10
    rcx = v3151;

    // 0x1406e6aa0: mov r14, r10
    r14 = v3151;

    // 0x1406e6ae1: mov rcx, r12
    rcx = v2798;

    // 0x1406e6b08: mov rax, r13
    rax = v2792;

    // 0x1406e6b0b: mov rdi, r15
    rdi = v2794;

    // 0x1406e6b15: mov r9, rbx
    r9 = v3310;

    // 0x1406e6b4a: mov r9, qword ptr [rbp - 0x30]
    r9 = v3228;

    // 0x1406e6b4e: imul rdx, r9
    rdx = v2886;

    // 0x1406e6b52: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3000;

    // 0x1406e6b59: mov r13, qword ptr [rbp - 0x28]
    r13 = v2831;

    // 0x1406e6b5d: imul rdx, r13
    rdx = v3388;

    // 0x1406e6b68: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1406e6b6f: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x1406e6b7a: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1406e6b8d: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x1406e6b98: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x1406e6ba6: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1406e6bb4: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x1406e6bc2: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x1406e6bd0: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x1406e6bde: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1406e6bec: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1406e6c0a: imul r15, rax
    r15 = v3330;

    // 0x1406e6c1f: mov r15, qword ptr [rbp - 0x58]
    r15 = v2798;

    // 0x1406e6c26: mov rdx, rbx
    rdx = v3310;

    // 0x1406e6c29: mov r11, rbx
    r11 = v3310;

    // 0x1406e6c3f: mov r11, rdi
    r11 = v3340;

    // 0x1406e6c4f: imul rbx, rax
    rbx = v3639;

    // 0x1406e6c56: mov rdi, r9
    rdi = v3380;

    // 0x1406e6c59: imul r12, r9
    r12 = v3278;

    // 0x1406e6c60: imul r12, r13
    r12 = v3685;

    // 0x1406e6c75: mov rsi, r15
    rsi = v3616;

    // 0x1406e6c97: add rcx, r8
    rcx = t1;

    // 0x1406e6ca1: imul r10, r13
    r10 = v3606;

    // 0x1406e6ca5: imul r14, r13
    r14 = v3671;

    // 0x1406e6cb3: mov r13, qword ptr [rbp - 0x50]
    r13 = v2796;

    // 0x1406e6cb7: mov r8, r13
    r8 = v3788;

    // 0x1406e6cc7: mov rbx, r13
    rbx = v3788;

    // 0x1406e6cdc: or r15, rax
    r15 = v3801;

    // 0x1406e6cec: mov r9, rsi
    r9 = v3717;

    // 0x1406e6d00: mov rax, qword ptr [rbp - 0x48]
    rax = v3558;

    // 0x1406e6d19: add r8, rcx
    r8 = v3904;

    // 0x1406e6d26: imul r8, rdi
    r8 = v3912;

    // 0x1406e6d3a: mov r12, rdx
    r12 = v3625;

    // 0x1406e6d41: mov rcx, rdx
    rcx = v3625;

    // 0x1406e6d64: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3584;

    // 0x1406e6d68: imul r15, rdx
    r15 = v3976;

    // 0x1406e6d6f: mov r15, rsi
    r15 = v3920;

    // 0x1406e6d72: mov rax, qword ptr [rbp - 0x20]
    rax = v3693;

    // 0x1406e6d88: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2831;

    // 0x1406e6d8c: imul r8, rsi
    r8 = v3934;

    // 0x1406e6d98: imul rcx, rsi
    rcx = v4008;

    // 0x1406e6d9c: mov r14, rsi
    r14 = v4046;

    // 0x1406e6dc0: imul rsi, rdx
    rsi = v4092;

    // 0x1406e6de1: mov rdx, r8
    rdx = v4054;

    // 0x1406e6de4: mov rax, r8
    rax = v4054;

    // 0x1406e6dea: add rax, rax
    rax = v4136;

    // 0x1406e6ded: add rsi, r8
    rsi = v4130;

    // 0x1406e6df0: mov rdi, rsi
    rdi = v4151;

    // 0x1406e6df3: sub rsi, rax
    rsi = v4151;

    // 0x1406e6df6: imul rcx, r14
    rcx = v4122;

    // 0x1406e6e12: add r10, qword ptr [rbp - 0xd0]
    r10 = v3740;

    // 0x1406e6e20: mov rax, rdx
    rax = v4132;

    // 0x1406e6e23: mov rcx, rdx
    rcx = v4132;

    // 0x1406e6e3f: lea rdx, [rax + r13]
    rdx = v4263;

    // 0x1406e6e5a: add rdx, rbx
    rdx = v4292;

    // 0x1406e6e77: imul r10, qword ptr [rbp - 0xd8]
    r10 = t2;

    // 0x1406e6e7f: mov rax, r10
    rax = v4334;

    // 0x1406e6e82: and rax, r8
    rax = t3;

    // 0x1406e6e85: mov rsi, rcx
    rsi = v4225;

    // 0x1406e6e8f: add rcx, r10
    rcx = v4334;

    // 0x1406e6e92: and rcx, r8
    rcx = t4;

    // 0x1406e6ea0: shr r10, 0x25
    r10 = t5;

    // 0x1406e6ea7: adc r10d, esi
    r10 = t6;

    // 0x1406e6eaa: shl r10, 0x25
    r10 = t7;

    // 0x1406e6eae: or r10, rcx
    r10 = t8;

    // 0x1406e6ebb: mov rbx, r10
    rbx = v4424;

    // 0x1406e6ebe: xor rbx, r9
    rbx = t9;

    // 0x1406e6ec1: imul rbx, r9
    rbx = t10;

    // 0x1406e6ec5: mov rcx, rbx
    rcx = v4442;

    // 0x1406e6ec8: shr rcx, 0x3c
    rcx = t11;

    // 0x1406e6ecc: mov r8, rbx
    r8 = v4442;

    // 0x1406e6ecf: shr r8, 0x20
    r8 = t12;

    // 0x1406e6ed3: shr r8, cl
    r8 = t13;

    // 0x1406e6ee0: mov rsi, r10
    rsi = v4424;

    // 0x1406e6ee3: xor rsi, rax
    rsi = t14;

    // 0x1406e6ee6: imul rsi, rax
    rsi = t15;

    // 0x1406e6eea: mov rcx, rsi
    rcx = v4482;

    // 0x1406e6eed: shr rcx, 0x3c
    rcx = t16;

    // 0x1406e6ef1: mov rdi, rsi
    rdi = v4482;

    // 0x1406e6ef4: shr rdi, 0x20
    rdi = t17;

    // 0x1406e6ef8: shr rdi, cl
    rdi = t18;

    // 0x1406e6efb: xor r8, rbx
    r8 = t19;

    // 0x1406e6efe: imul r8, r9
    r8 = t20;

    // 0x1406e6f02: xor rdi, rsi
    rdi = t21;

    // 0x1406e6f05: imul rdi, rax
    rdi = t22;

    // 0x1406e6f09: xor r8, rdi
    r8 = t23;

    // 0x1406e6f16: xor r12, r8
    r12 = t24;

    // 0x1406e6f23: mov rsi, r10
    rsi = v4424;

    // 0x1406e6f26: xor rsi, rax
    rsi = t25;

    // 0x1406e6f29: imul rsi, rax
    rsi = t26;

    // 0x1406e6f2d: mov rcx, rsi
    rcx = v4560;

    // 0x1406e6f30: shr rcx, 0x3c
    rcx = t27;

    // 0x1406e6f34: mov r8, rsi
    r8 = v4560;

    // 0x1406e6f37: shr r8, 0x20
    r8 = t28;

    // 0x1406e6f3b: shr r8, cl
    r8 = t29;

    // 0x1406e6f3e: xor r8, rsi
    r8 = t30;

    // 0x1406e6f41: imul r8, rax
    r8 = t31;

    // 0x1406e6f45: xor r8, rdi
    r8 = t32;

    // 0x1406e6f59: xor r13, r8
    r13 = t33;

    // 0x1406e6f5f: mov rax, r13
    rax = v4620;

    // 0x1406e6f62: or rax, r12
    rax = t34;

    // 0x1406e6f65: sete r8b
    r8 = t35;

    // 0x1406e6f73: mov rsi, r10
    rsi = v4424;

    // 0x1406e6f76: xor rsi, rax
    rsi = t36;

    // 0x1406e6f79: imul rsi, rax
    rsi = t37;

    // 0x1406e6f7d: mov rcx, rsi
    rcx = v4656;

    // 0x1406e6f80: shr rcx, 0x3c
    rcx = t38;

    // 0x1406e6f84: mov r14, rsi
    r14 = v4656;

    // 0x1406e6f87: shr r14, 0x20
    r14 = t39;

    // 0x1406e6f8b: shr r14, cl
    r14 = t40;

    // 0x1406e6f8e: xor r14, rsi
    r14 = t41;

    // 0x1406e6f91: imul r14, rax
    r14 = t42;

    // 0x1406e6f95: xor r14, rdi
    r14 = t43;

    // 0x1406e6fa2: xor r11, r14
    r11 = t44;

    // 0x1406e6faa: sete al
    rax = t45;

    // 0x1406e6fad: and eax, r8d
    rax = t46;

    // 0x1406e6fb0: mov rsi, rax
    rsi = v4717;

    // 0x1406e6fc1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2798;

    // 0x1406e6fd9: imul rdx, rsi
    rdx = t47;

    // 0x1406e6fdd: mov rax, qword ptr [rbp - 0x40]
    rax = v3000;

    // 0x1406e6fe1: add rax, rdx
    rax = t48;

    // 0x1406e6fe9: sub rcx, rdx
    rcx = t49;

    // 0x1406e6fec: imul rcx, qword ptr [rbp - 0x30]
    rcx = v4784;

    // 0x1406e6ff1: add rcx, rax
    rcx = t50;

    // 0x1406e6ff4: imul rcx, qword ptr [rbp - 0x28]
    rcx = v4796;

    // 0x1406e7000: mov r14, qword ptr [rcx + rax]
    r14 = v4175;

    // 0x1406e7018: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3625;

    // 0x1406e703d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3452;

    // 0x1406e7041: mov rax, rsi
    rax = v4872;

    // 0x1406e7054: mov rcx, r14
    rcx = v4810;

    // 0x1406e7088: mov rsi, r14
    rsi = v4971;

    // 0x1406e7092: mov rcx, rsi
    rcx = v4989;

    // 0x1406e7099: mov rdi, rsi
    rdi = v4989;

    // 0x1406e70b4: mov rsi, r14
    rsi = v4971;

    // 0x1406e70be: mov rcx, rsi
    rcx = v5040;

    // 0x1406e70c5: mov r8, rsi
    r8 = v5040;

    // 0x1406e70ff: mov rsi, r14
    rsi = v4971;

    // 0x1406e7109: mov rcx, rsi
    rcx = v5128;

    // 0x1406e7110: mov r8, rsi
    r8 = v5128;

    // 0x1406e7117: shr r8, cl
    r8 = v5143;

    // 0x1406e714c: mov rsi, r14
    rsi = v4971;

    // 0x1406e7156: mov rcx, rsi
    rcx = v5231;

    // 0x1406e715d: mov r8, rsi
    r8 = v5231;

    // 0x1406e7194: or r11, r13
    r11 = t51;

    // 0x1406e719e: or r11, r12
    r11 = t52;

    // 0x1406e71a1: setne cl
    rcx = t53;

    // 0x1406e71a4: mov rdx, rcx
    rdx = v5342;

    // 0x1406e71ae: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2848;

    // 0x1406e71c7: or rax, rdx
    rax = v5344;

    // 0x1406e71ca: imul rax, r15
    rax = t54;

    // 0x1406e71ce: add rcx, r15
    rcx = v4844;

    // 0x1406e71d1: sub rcx, rax
    rcx = t55;

    // 0x1406e71d4: mov r12, qword ptr [rbp - 0x10]
    r12 = v4854;

    // 0x1406e71db: add r9, rax
    r9 = t56;

    // 0x1406e71e8: add rax, r9
    rax = t57;

    // 0x1406e71eb: imul rcx, qword ptr [rbp - 0x30]
    rcx = v5400;

    // 0x1406e71f0: add rax, rcx
    rax = t58;

    // 0x1406e71f7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2798;

    // 0x1406e7201: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2796;

    // 0x1406e7205: mov rsi, rdi
    rsi = v5473;

    // 0x1406e720b: imul rax, qword ptr [rbp - 0x28]
    rax = v5440;

    // 0x1406e7210: add r12, rax
    r12 = t59;

    // 0x1406e7217: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3504;

    // 0x1406e721e: mov eax, edx
    rax = t60;

    // 0x1406e722d: shr rdx, cl
    rdx = t61;

    // 0x1406e7237: add rsi, rax
    rsi = v5525;

    // 0x1406e723a: add rdx, rsi
    rdx = v5547;

    // 0x1406e723f: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3465;

    // 0x1406e724b: lea r8d, [rdx + r12]
    r8 = t62;

    // 0x1406e724f: mov eax, r8d
    rax = t62;

    // 0x1406e7252: sub r8d, ecx
    r8 = t62;

    // 0x1406e7255: mov rdi, r12
    rdi = v5565;

    // 0x1406e7258: shr rdi, 0x1b
    rdi = t63;

    // 0x1406e725c: mov rcx, rdx
    rcx = v5555;

    // 0x1406e726b: mov ecx, r12d
    rcx = t64;

    // 0x1406e726e: and ecx, r9d
    rcx = t65;

    // 0x1406e7271: and eax, r9d
    rax = t66;

    // 0x1406e7274: and r8d, r9d
    r8 = t67;

    // 0x1406e7277: mov r15, r12
    r15 = v5565;

    // 0x1406e727a: shr r15, 0x1c
    r15 = t68;

    // 0x1406e727e: mov r11, rdx
    r11 = v5555;

    // 0x1406e7285: lea r13d, [r11 + r15]
    r13 = t69;

    // 0x1406e7289: and r15d, r9d
    r15 = t70;

    // 0x1406e729c: add r13d, esi
    r13 = t69;

    // 0x1406e729f: mov ecx, r13d
    rcx = t69;

    // 0x1406e72a2: and ecx, r9d
    rcx = t71;

    // 0x1406e72a5: sub r13d, edi
    r13 = t69;

    // 0x1406e72a8: sub r13d, ebx
    r13 = t69;

    // 0x1406e72ab: and r9d, r13d
    r9 = t72;

    // 0x1406e72ae: shl r13, 0x1c
    r13 = t73;

    // 0x1406e72b2: or r8, r13
    r8 = t74;

    // 0x1406e72b5: mov rax, r12
    rax = v5565;

    // 0x1406e72b8: shr rax, 0x37
    rax = t75;

    // 0x1406e72bc: mov r13, rdx
    r13 = v5555;

    // 0x1406e72c5: mov rdx, r12
    rdx = v5565;

    // 0x1406e72c8: shr rdx, 0x38
    rdx = t76;

    // 0x1406e72d3: seta r15b
    r15 = t77;

    // 0x1406e72e8: or sil, r15b
    rsi = t78;

    // 0x1406e72ee: seta cl
    rcx = t79;

    // 0x1406e7306: add r13b, dl
    r13 = t80;

    // 0x1406e7309: add r13b, sil
    r13 = t81;

    // 0x1406e730c: sub r13b, bl
    r13 = t81;

    // 0x1406e7319: and rcx, r8
    rcx = t82;

    // 0x1406e731c: movzx eax, r13b
    rax = t83;

    // 0x1406e7320: shl rax, 0x38
    rax = t84;

    // 0x1406e7324: or rcx, rax
    rcx = t85;

    // 0x1406e7327: mov rsi, rcx
    rsi = v5951;

    // 0x1406e7334: mov r11, qword ptr [rbp - 0x58]
    r11 = v2798;

    // 0x1406e7358: imul rdx, qword ptr [rbp - 0x30]
    rdx = v5990;

    // 0x1406e736e: sub rax, rsi
    rax = t86;

    // 0x1406e737b: add rcx, rax
    rcx = t87;

    // 0x1406e737e: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2831;

    // 0x1406e7382: imul rcx, rbx
    rcx = v6039;

    // 0x1406e7386: add rcx, rsi
    rcx = t88;

    // 0x1406e7393: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5488;

    // 0x1406e73a5: mov r9, qword ptr [rbp - 0x50]
    r9 = v2796;

    // 0x1406e73a9: mov rdx, r9
    rdx = v6078;

    // 0x1406e73ac: xor rdx, rax
    rdx = v6076;

    // 0x1406e73b3: mov rcx, rdx
    rcx = v6089;

    // 0x1406e73ba: mov rdi, rdx
    rdi = v6089;

    // 0x1406e73ce: mov r8, r9
    r8 = v6078;

    // 0x1406e73d1: mov r15, r9
    r15 = v6078;

    // 0x1406e73d4: xor r8, rsi
    r8 = v6118;

    // 0x1406e73db: mov rcx, r8
    rcx = v6131;

    // 0x1406e73e2: mov r9, r8
    r9 = v6131;

    // 0x1406e7414: mov rsi, r15
    rsi = v6122;

    // 0x1406e7417: xor rsi, rax
    rsi = v6199;

    // 0x1406e741e: mov rcx, rsi
    rcx = v6210;

    // 0x1406e7425: mov r8, rsi
    r8 = v6210;

    // 0x1406e7450: mov r8, r15
    r8 = v6122;

    // 0x1406e7453: xor r8, rax
    r8 = v6266;

    // 0x1406e745a: mov rcx, r8
    rcx = v6277;

    // 0x1406e7461: mov r9, r8
    r9 = v6277;

    // 0x1406e7468: shr r9, cl
    r9 = v6292;

    // 0x1406e7494: mov r8, r15
    r8 = v6122;

    // 0x1406e7497: xor r8, rsi
    r8 = v6349;

    // 0x1406e749e: mov rcx, r8
    rcx = v6360;

    // 0x1406e74a5: mov r9, r8
    r9 = v6360;

    // 0x1406e74d8: mov r15, r11
    r15 = v5962;

    // 0x1406e74e0: mov rsi, rax
    rsi = v6447;

    // 0x1406e74f1: sub r13, rdx
    r13 = v6467;

    // 0x1406e74fe: xor r10, rax
    r10 = t89;

    // 0x1406e7501: imul r10, rax
    r10 = t90;

    // 0x1406e7505: mov rcx, r10
    rcx = v6486;

    // 0x1406e7508: shr rcx, 0x3c
    rcx = t91;

    // 0x1406e750c: mov r9, r10
    r9 = v6486;

    // 0x1406e750f: shr r9, 0x20
    r9 = t92;

    // 0x1406e7513: shr r9, cl
    r9 = t93;

    // 0x1406e7516: imul r13, rsi
    r13 = v6469;

    // 0x1406e751a: add r13, rdx
    r13 = v6515;

    // 0x1406e751d: xor r9, r10
    r9 = t94;

    // 0x1406e7520: imul r9, rax
    r9 = t95;

    // 0x1406e752e: mov r10, r12
    r10 = v5565;

    // 0x1406e7531: mov rsi, r12
    rsi = v5565;

    // 0x1406e7534: xor rsi, rax
    rsi = t96;

    // 0x1406e7537: imul rsi, rax
    rsi = t97;

    // 0x1406e753b: mov rcx, rsi
    rcx = v6551;

    // 0x1406e753e: shr rcx, 0x3c
    rcx = t98;

    // 0x1406e7542: mov rdx, rsi
    rdx = v6551;

    // 0x1406e7545: shr rdx, 0x20
    rdx = t99;

    // 0x1406e7549: shr rdx, cl
    rdx = t100;

    // 0x1406e754c: xor r9, qword ptr [rbp - 0x88]
    r9 = t101;

    // 0x1406e755a: xor rdx, rsi
    rdx = t102;

    // 0x1406e755d: imul rdx, rax
    rdx = t103;

    // 0x1406e756b: mov rsi, r12
    rsi = v5565;

    // 0x1406e756e: xor rsi, rax
    rsi = t104;

    // 0x1406e7571: imul rsi, rax
    rsi = t105;

    // 0x1406e7575: mov rcx, rsi
    rcx = v6620;

    // 0x1406e7578: shr rcx, 0x3c
    rcx = t106;

    // 0x1406e757c: mov rdi, rsi
    rdi = v6620;

    // 0x1406e757f: shr rdi, 0x20
    rdi = t107;

    // 0x1406e7583: shr rdi, cl
    rdi = t108;

    // 0x1406e7586: xor rdi, rsi
    rdi = t109;

    // 0x1406e7589: imul rdi, rax
    rdi = t110;

    // 0x1406e758d: xor rdi, rdx
    rdi = t111;

    // 0x1406e759a: xor r11, rdi
    r11 = t112;

    // 0x1406e75ae: mov rdi, r12
    rdi = v5565;

    // 0x1406e75b1: xor rdi, rsi
    rdi = t113;

    // 0x1406e75b4: imul rdi, rsi
    rdi = t114;

    // 0x1406e75b8: mov rcx, rdi
    rcx = v6698;

    // 0x1406e75bb: shr rcx, 0x3c
    rcx = t115;

    // 0x1406e75bf: mov rax, rdi
    rax = v6698;

    // 0x1406e75c2: shr rax, 0x20
    rax = t116;

    // 0x1406e75c6: shr rax, cl
    rax = t117;

    // 0x1406e75c9: xor rax, rdi
    rax = t118;

    // 0x1406e75cc: imul rax, rsi
    rax = t119;

    // 0x1406e75d0: xor rax, rdx
    rax = t120;

    // 0x1406e75dd: mov rdi, r12
    rdi = v5565;

    // 0x1406e75e0: xor rdi, rsi
    rdi = t121;

    // 0x1406e75e3: imul rdi, rsi
    rdi = t122;

    // 0x1406e75e7: mov rcx, rdi
    rcx = v6756;

    // 0x1406e75ea: shr rcx, 0x3c
    rcx = t123;

    // 0x1406e75ee: mov r8, rdi
    r8 = v6756;

    // 0x1406e75f1: shr r8, 0x20
    r8 = t124;

    // 0x1406e75f5: shr r8, cl
    r8 = t125;

    // 0x1406e7602: xor rcx, rax
    rcx = t126;

    // 0x1406e760c: xor r8, rdi
    r8 = t127;

    // 0x1406e760f: imul r8, rsi
    r8 = t128;

    // 0x1406e7613: xor r8, rdx
    r8 = t129;

    // 0x1406e7620: xor rax, r8
    rax = t130;

    // 0x1406e7623: mov rdi, rax
    rdi = v6825;

    // 0x1406e7635: sub r9, r13
    r9 = t131;

    // 0x1406e7642: add rsi, r9
    rsi = t132;

    // 0x1406e7645: mov r12, qword ptr [rbp - 0x18]
    r12 = v4717;

    // 0x1406e7649: mov r15, rbx
    r15 = v6047;

    // 0x1406e764c: and r12d, r15d
    r12 = t133;

    // 0x1406e764f: imul rsi, r12
    rsi = t134;

    // 0x1406e7653: mov rbx, r12
    rbx = v6881;

    // 0x1406e765a: mov rax, rcx
    rax = v6787;

    // 0x1406e765d: or rax, r11
    rax = t135;

    // 0x1406e7663: or rax, rdi
    rax = t136;

    // 0x1406e7666: sete r11b
    r11 = t137;

    // 0x1406e7674: xor r10, rax
    r10 = t138;

    // 0x1406e7677: imul r10, rax
    r10 = t139;

    // 0x1406e767b: mov rcx, r10
    rcx = v6939;

    // 0x1406e767e: shr rcx, 0x3c
    rcx = t140;

    // 0x1406e7682: mov rdi, r10
    rdi = v6939;

    // 0x1406e7685: shr rdi, 0x20
    rdi = t141;

    // 0x1406e7689: shr rdi, cl
    rdi = t142;

    // 0x1406e768c: xor rdi, r10
    rdi = t143;

    // 0x1406e768f: imul rdi, rax
    rdi = t144;

    // 0x1406e7693: xor rdi, rdx
    rdi = t145;

    // 0x1406e769a: mov rcx, rdi
    rcx = v6979;

    // 0x1406e769d: sub rcx, r13
    rcx = t146;

    // 0x1406e76a0: sub rcx, rsi
    rcx = t147;

    // 0x1406e76ad: add rax, rcx
    rax = t148;

    // 0x1406e76b0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5203;

    // 0x1406e76d5: mov rcx, r14
    rcx = v7052;

    // 0x1406e76dc: mov rdi, r14
    rdi = v7052;

    // 0x1406e76e9: mov r12, rdx
    r12 = v7081;

    // 0x1406e76f7: and r11d, r15d
    r11 = t149;

    // 0x1406e76fe: imul rax, r11
    rax = t150;

    // 0x1406e7702: lea r10, [rsi + rax]
    r10 = t151;

    // 0x1406e7706: sub r9, r10
    r9 = t152;

    // 0x1406e7713: add r8, r9
    r8 = t153;

    // 0x1406e7716: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3228;

    // 0x1406e7727: mov r14, qword ptr [rbp - 0x50]
    r14 = v2796;

    // 0x1406e772b: xor r14, r9
    r14 = v7160;

    // 0x1406e7732: mov rcx, r14
    rcx = v7171;

    // 0x1406e7739: mov r11, r14
    r11 = v7171;

    // 0x1406e7755: mov rcx, r11
    rcx = v7211;

    // 0x1406e775b: sub rcx, rsi
    rcx = t154;

    // 0x1406e775e: sub rcx, rax
    rcx = t155;

    // 0x1406e7768: add r8, rdi
    r8 = t156;

    // 0x1406e7773: sub rcx, r8
    rcx = v7247;

    // 0x1406e7780: add rax, rcx
    rax = t157;

    // 0x1406e7783: imul rax, rdx
    rax = v7303;

    // 0x1406e7787: sub rcx, rax
    rcx = t158;

    // 0x1406e7794: add rsi, rcx
    rsi = t159;

    // 0x1406e779b: add r13, r10
    r13 = t160;

    // 0x1406e779e: add r13, r8
    r13 = v7341;

    // 0x1406e77a1: add r13, rax
    r13 = t161;

    // 0x1406e77ae: add rcx, r13
    rcx = t162;

    // 0x1406e77b1: mov rax, qword ptr [rbp - 0x48]
    rax = v3558;

    // 0x1406e77bb: mov rbx, rax
    rbx = v7377;

    // 0x1406e77be: add rcx, rsi
    rcx = v7367;

    // 0x1406e77c1: mov r11, rcx
    r11 = v7390;

    // 0x1406e77cb: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3426;

    // 0x1406e77d2: mov r8, qword ptr [rbp - 0x78]
    r8 = v3452;

    // 0x1406e77d6: sub rsi, r8
    rsi = t163;

    // 0x1406e77dd: mov rax, qword ptr [rbp - 0x110]
    rax = v5342;

    // 0x1406e77e4: or al, r9b
    rax = t53;

    // 0x1406e77e7: movzx eax, al
    rax = t164;

    // 0x1406e77ea: mov r14, qword ptr [rbp - 0x60]
    r14 = v6447;

    // 0x1406e77f1: and ecx, eax
    rcx = t165;

    // 0x1406e77f3: mov r10, r12
    r10 = v7088;

    // 0x1406e77f6: or r10, rdx
    r10 = v7153;

    // 0x1406e77fd: mov r15, rdx
    r15 = v7153;

    // 0x1406e7800: or rcx, qword ptr [rbp - 0x10]
    rcx = t166;

    // 0x1406e7804: or rcx, r10
    rcx = t167;

    // 0x1406e7807: imul rcx, rsi
    rcx = t168;

    // 0x1406e780b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4020;

    // 0x1406e7812: sub rdi, rcx
    rdi = t169;

    // 0x1406e7819: mov r10, rbx
    r10 = v7388;

    // 0x1406e781c: add rdi, rcx
    rdi = v7486;

    // 0x1406e781f: add rdi, r8
    rdi = t170;

    // 0x1406e7826: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2798;

    // 0x1406e7830: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4225;

    // 0x1406e7844: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4175;

    // 0x1406e784b: mov r13, qword ptr [rbp - 0x120]
    r13 = v4245;

    // 0x1406e7863: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4375;

    // 0x1406e7880: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3439;

    // 0x1406e7887: sub rsi, rcx
    rsi = t171;

    // 0x1406e788e: add rsi, rcx
    rsi = v7657;

    // 0x1406e7891: mov r13, rsi
    r13 = v7671;

    // 0x1406e7894: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6825;

    // 0x1406e789b: or rdx, qword ptr [rbp - 0xf8]
    rdx = t172;

    // 0x1406e78a2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2796;

    // 0x1406e78a6: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3465;

    // 0x1406e78ad: sub rcx, rdi
    rcx = v7692;

    // 0x1406e78c3: or rdx, qword ptr [rbp - 0x100]
    rdx = t173;

    // 0x1406e78ca: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3295;

    // 0x1406e78d4: mov r9, qword ptr [rbp - 0x20]
    r9 = v7522;

    // 0x1406e78e0: mov r9, rdx
    r9 = v7731;

    // 0x1406e78e3: setne bl
    rbx = t174;

    // 0x1406e78e6: or bl, r8b
    rbx = t174;

    // 0x1406e78e9: and sil, bl
    rsi = t175;

    // 0x1406e78ec: movzx esi, sil
    rsi = t176;

    // 0x1406e78f0: and esi, eax
    rsi = t177;

    // 0x1406e78f2: or al, byte ptr [rbp - 4]
    rax = t178;

    // 0x1406e78fb: or dl, al
    rdx = t179;

    // 0x1406e78fd: movzx eax, dl
    rax = t180;

    // 0x1406e7900: and eax, esi
    rax = t181;

    // 0x1406e7902: mov r13, r15
    r13 = v7470;

    // 0x1406e7905: or eax, r13d
    rax = t182;

    // 0x1406e7908: imul rax, rcx
    rax = t183;

    // 0x1406e790c: add rax, rdi
    rax = v7843;

    // 0x1406e7913: mov rax, qword ptr [rbp - 0xb8]
    rax = v4810;

    // 0x1406e791a: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3491;

    // 0x1406e7921: sub rax, rsi
    rax = t184;

    // 0x1406e7928: mov r8, r10
    r8 = v7512;

    // 0x1406e792b: add rax, rsi
    rax = v7868;

    // 0x1406e7943: mov rax, qword ptr [rbp - 0x108]
    rax = v5958;

    // 0x1406e794a: sub r9, rax
    r9 = t185;

    // 0x1406e794d: imul r9, r14
    r9 = v7911;

    // 0x1406e7951: add r9, rax
    r9 = t186;

    // 0x1406e7962: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7109;

    // 0x1406e7966: imul r10, rcx
    r10 = t187;

    // 0x1406e796a: mov rax, qword ptr [rbp - 0x88]
    rax = v6580;

    // 0x1406e7971: sub rax, r10
    rax = t188;

    // 0x1406e797e: add r15, rax
    r15 = t189;

    // 0x1406e7981: add r15, qword ptr [rbp - 0x80]
    r15 = t190;

    // 0x1406e799e: add rax, rdi
    rax = v7981;

    // 0x1406e79a1: imul rax, r14
    rax = v7983;

    // 0x1406e79b9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6881;

    // 0x1406e79bd: imul rdx, rbx
    rdx = t191;

    // 0x1406e79c5: mov rax, rcx
    rax = v7941;

    // 0x1406e79c8: or rbx, rcx
    rbx = t192;

    // 0x1406e79cb: sub rdi, rdx
    rdi = t193;

    // 0x1406e79d8: add rcx, rdi
    rcx = t194;

    // 0x1406e79db: imul rcx, rax
    rcx = t195;

    // 0x1406e79e3: or r12, rbx
    r12 = v8043;

    // 0x1406e79e6: mov rsi, r13
    rsi = v7833;

    // 0x1406e79ed: or rsi, r8
    rsi = v8090;

    // 0x1406e79f0: or rsi, r12
    rsi = t196;

    // 0x1406e79f3: mov rdx, r12
    rdx = v8083;

    // 0x1406e79f6: mov r11, qword ptr [rbp - 0x40]
    r11 = v7088;

    // 0x1406e79fa: or rdx, r11
    rdx = v8117;

    // 0x1406e79fd: or rsi, r11
    rsi = v8110;

    // 0x1406e7a04: sub rdi, rcx
    rdi = t197;

    // 0x1406e7a11: add rax, rdi
    rax = t198;

    // 0x1406e7a1c: or r11, rbx
    r11 = v8043;

    // 0x1406e7a29: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2796;

    // 0x1406e7a31: sub rcx, r9
    rcx = t199;

    // 0x1406e7a34: imul rcx, r11
    rcx = t200;

    // 0x1406e7a38: sub rax, r9
    rax = t199;

    // 0x1406e7a3b: mov r14, qword ptr [rbp - 0x150]
    r14 = v4033;

    // 0x1406e7a42: sub r14, r9
    r14 = t199;

    // 0x1406e7a45: add r9, rcx
    r9 = t201;

    // 0x1406e7a48: sub rax, rcx
    rax = t202;

    // 0x1406e7a4b: sub r14, rcx
    r14 = t203;

    // 0x1406e7a4e: imul rax, r13
    rax = v8225;

    // 0x1406e7a52: add r9, rax
    r9 = t204;

    // 0x1406e7a55: sub r14, rax
    r14 = t205;

    // 0x1406e7a5c: add r14, r9
    r14 = v8245;

    // 0x1406e7a5f: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3295;

    // 0x1406e7a7c: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3504;

    // 0x1406e7a83: imul rcx, r14
    rcx = t206;

    // 0x1406e7a87: imul rdx, r14
    rdx = t207;

    // 0x1406e7a99: imul rax, rdx
    rax = t208;

    // 0x1406e7a9d: add rax, rcx
    rax = t209;

    // 0x1406e7aa0: imul r9, r14
    r9 = t210;

    // 0x1406e7aae: mov r8, qword ptr [rbp - 0x58]
    r8 = v2798;

    // 0x1406e7ab5: add rcx, r9
    rcx = t211;

    // 0x1406e7ac2: imul rdx, r9
    rdx = t212;

    // 0x1406e7ad0: add r9, rcx
    r9 = t213;

    // 0x1406e7ad3: add r9, rdx
    r9 = t214;

    // 0x1406e7ad6: imul r9, r13
    r9 = v8355;

    // 0x1406e7ada: add r9, rax
    r9 = t215;

    // 0x1406e7ae5: mov rax, qword ptr [rbp - 0xd8]
    rax = v3517;

    // 0x1406e7aec: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4225;

    // 0x1406e7af3: sub rcx, rax
    rcx = t216;

    // 0x1406e7af6: mov r9, qword ptr [rbp - 0x48]
    r9 = v7882;

    // 0x1406e7afe: add rcx, rax
    rcx = v8386;

    // 0x1406e7b13: imul rax, rsi
    rax = t217;

    // 0x1406e7b21: add rcx, rax
    rcx = t218;

    // 0x1406e7b24: imul rcx, qword ptr [rbp - 0x170]
    rcx = t219;

    // 0x1406e7b34: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3543;

    // 0x1406e7b3b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4810;

    // 0x1406e7b42: sub rdx, rcx
    rdx = t220;

    // 0x1406e7b45: imul rdx, r11
    rdx = t221;

    // 0x1406e7b56: sub rax, rcx
    rax = t222;

    // 0x1406e7b59: add rcx, rdx
    rcx = t223;

    // 0x1406e7b5c: sub rax, rdx
    rax = t224;

    // 0x1406e7b69: add rdx, rax
    rdx = t225;

    // 0x1406e7b6c: imul rdx, r13
    rdx = v8505;

    // 0x1406e7b70: add rdx, rcx
    rdx = t226;

    // 0x1406e7b7b: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3740;

    // 0x1406e7b82: add rdx, r14
    rdx = t227;

    // 0x1406e7b85: mov rax, qword ptr [rbp - 0x60]
    rax = v6447;

    // 0x1406e7b89: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3759;

    // 0x1406e7b90: imul rax, rcx
    rax = v8548;

    // 0x1406e7b94: sub rdx, rax
    rdx = t228;

    // 0x1406e7b97: imul rdx, rbx
    rdx = t229;

    // 0x1406e7b9b: sub rcx, rax
    rcx = t230;

    // 0x1406e7b9e: sub rcx, rdx
    rcx = t231;

    // 0x1406e7ba1: imul rcx, qword ptr [rbp - 0x28]
    rcx = v8574;

    // 0x1406e7ba6: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4204;

    // 0x1406e7bad: sub rsi, rax
    rsi = t232;

    // 0x1406e7bb0: add rax, qword ptr [rbp - 0x168]
    rax = t233;

    // 0x1406e7bb7: sub rsi, rdx
    rsi = t234;

    // 0x1406e7bba: add rax, rdx
    rax = t235;

    // 0x1406e7bbd: sub rsi, rcx
    rsi = t236;

    // 0x1406e7bc0: add rax, rcx
    rax = t237;

    // 0x1406e7bcd: add rcx, rax
    rcx = t238;

    // 0x1406e7bd4: add rcx, rsi
    rcx = v8638;

    // 0x1406e7bdf: mov rax, qword ptr [rbp - 0x30]
    rax = v7211;

    // 0x1406e7be3: sub rax, r10
    rax = t239;

    // 0x1406e7be6: sub rax, r15
    rax = v8671;

    // 0x1406e7be9: mov rcx, rax
    rcx = v8679;

    // 0x1406e7bf6: add rax, rcx
    rax = t240;

    // 0x1406e7bf9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3413;

    // 0x1406e7bfd: add r10, rdx
    r10 = t241;

    // 0x1406e7c00: add r10, r15
    r10 = v8701;

    // 0x1406e7c0d: add rcx, r10
    rcx = t242;

    // 0x1406e7c10: imul rax, r13
    rax = v8691;

    // 0x1406e7c14: add rcx, rax
    rcx = t243;

    // 0x1406e7c2c: add rax, qword ptr [rbp - 0x70]
    rax = t244;

    // 0x1406e7c47: mov r8, qword ptr [rbp - 0x10]
    r8 = v8157;

    // 0x1406e7c4b: sub rdi, r8
    rdi = v8139;

    // 0x1406e7c58: add rcx, rdi
    rcx = t245;

    // 0x1406e7c5b: imul rcx, r13
    rcx = v8797;

    // 0x1406e7c5f: sub rdi, rcx
    rdi = t246;

    // 0x1406e7c6c: add rdx, rdi
    rdx = t247;

    // 0x1406e7c73: add rax, qword ptr [rbp - 0xe0]
    rax = v3478;

    // 0x1406e7c7e: add rax, qword ptr [rbp - 0x78]
    rax = t248;

    // 0x1406e7c82: add rax, qword ptr [rbp - 0x18]
    rax = t249;

    // 0x1406e7c86: add rax, r8
    rax = v8855;

    // 0x1406e7c89: add rax, rcx
    rax = t250;

    // 0x1406e7c8c: add rax, rdx
    rax = v8871;

    // 0x1406e7c8f: add rax, qword ptr [rbp - 0x90]
    rax = t251;

    // 0x1406e7ca0: add rcx, rax
    rcx = t252;

    // 0x1406e7caa: pop rbp
    rbp = v2057;

    // 0x1418603c7: mov rbp, rsp
    rbp = v8918;

    // 0x1418603d1: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1418603dd: mov r13, qword ptr [r12 + 0xe8]
    r13 = v7884;

    // 0x1418603e5: mov r15, qword ptr [r12 + 0x198]
    r15 = v8731;

    // 0x1418603f7: xor rax, r15
    rax = t253;

    // 0x141860409: seta sil
    rsi = t254;

    // 0x141860414: mov r9, rdi
    r9 = v8985;

    // 0x14186041a: mov rcx, r9
    rcx = v8989;

    // 0x14186041d: sub rcx, rax
    rcx = t255;

    // 0x14186042a: add rdx, rcx
    rdx = t256;

    // 0x14186042d: imul rdx, rsi
    rdx = t257;

    // 0x141860431: add rax, r8
    rax = t258;

    // 0x141860434: add rax, rdx
    rax = t259;

    // 0x141860441: mov r11, r13
    r11 = v8953;

    // 0x141860444: xor r11, r10
    r11 = t260;

    // 0x141860447: imul r11, r10
    r11 = t261;

    // 0x14186044b: mov rcx, r11
    rcx = v9048;

    // 0x14186044e: shr rcx, 0x3c
    rcx = t262;

    // 0x141860452: mov rdx, r11
    rdx = v9048;

    // 0x141860455: shr rdx, 0x20
    rdx = t263;

    // 0x141860459: shr rdx, cl
    rdx = t264;

    // 0x141860466: mov r14, r13
    r14 = v8953;

    // 0x141860469: xor r14, rbx
    r14 = t265;

    // 0x14186046c: imul r14, rbx
    r14 = t266;

    // 0x141860470: mov rcx, r14
    rcx = v9088;

    // 0x141860473: shr rcx, 0x3c
    rcx = t267;

    // 0x141860477: mov r8, r14
    r8 = v9088;

    // 0x14186047a: shr r8, 0x20
    r8 = t268;

    // 0x14186047e: shr r8, cl
    r8 = t269;

    // 0x141860481: xor rdx, r11
    rdx = t270;

    // 0x141860484: imul rdx, r10
    rdx = t271;

    // 0x141860488: xor r8, r14
    r8 = t272;

    // 0x14186048b: imul r8, rbx
    r8 = t273;

    // 0x14186048f: xor rdx, r8
    rdx = t274;

    // 0x14186049c: xor r10, rdx
    r10 = t275;

    // 0x1418604ad: mov r11, r13
    r11 = v8953;

    // 0x1418604b0: xor r11, rdx
    r11 = t276;

    // 0x1418604b3: imul r11, rdx
    r11 = t277;

    // 0x1418604b7: mov rcx, r11
    rcx = v9177;

    // 0x1418604ba: shr rcx, 0x3c
    rcx = t278;

    // 0x1418604be: mov rbx, r11
    rbx = v9177;

    // 0x1418604c1: shr rbx, 0x20
    rbx = t279;

    // 0x1418604c5: shr rbx, cl
    rbx = t280;

    // 0x1418604c8: xor rbx, r11
    rbx = t281;

    // 0x1418604cb: mov ecx, r15d
    rcx = t282;

    // 0x1418604ce: and ecx, esi
    rcx = t283;

    // 0x1418604d0: mov r14, rcx
    r14 = v9217;

    // 0x1418604d7: imul rbx, rdx
    rbx = t284;

    // 0x1418604db: xor rbx, r8
    rbx = t285;

    // 0x1418604e8: xor rcx, rbx
    rcx = t286;

    // 0x1418604eb: or rcx, r10
    rcx = t287;

    // 0x1418604ee: sete dl
    rdx = t288;

    // 0x1418604fb: mov r11, r13
    r11 = v8953;

    // 0x1418604fe: xor r11, r10
    r11 = t289;

    // 0x141860501: imul r11, r10
    r11 = t290;

    // 0x141860505: mov rcx, r11
    rcx = v9277;

    // 0x141860508: shr rcx, 0x3c
    rcx = t291;

    // 0x14186050c: mov rbx, r11
    rbx = v9277;

    // 0x14186050f: shr rbx, 0x20
    rbx = t292;

    // 0x141860513: shr rbx, cl
    rbx = t293;

    // 0x141860516: xor rbx, r11
    rbx = t294;

    // 0x141860519: mov ecx, esi
    rcx = t295;

    // 0x14186051b: and cl, dl
    rcx = t296;

    // 0x14186051d: imul rbx, r10
    rbx = t297;

    // 0x141860521: xor rbx, r8
    rbx = t298;

    // 0x141860536: sete dl
    rdx = t299;

    // 0x141860539: movzx ecx, cl
    rcx = t300;

    // 0x14186053c: and edx, ecx
    rdx = t301;

    // 0x141860542: or rdx, r14
    rdx = t302;

    // 0x141860553: imul rcx, rdx
    rcx = t303;

    // 0x141860561: add rdx, rcx
    rdx = t304;

    // 0x141860564: imul rdx, qword ptr [r12 + 0xf0]
    rdx = t305;

    // 0x141860574: mov rbx, qword ptr [r12]
    rbx = v7398;

    // 0x14186057c: mov rcx, qword ptr [r12 + 8]
    rcx = v7744;

    // 0x141860585: mov rcx, qword ptr [r12 + 0x30]
    rcx = v7679;

    // 0x14186058e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v7847;

    // 0x141860597: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418605a3: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1418605ab: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x1418605b3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8650;

    // 0x1418605de: xor rax, r15
    rax = t306;

    // 0x1418605e4: mov rcx, rdi
    rcx = v9526;

    // 0x1418605e7: sub rcx, rax
    rcx = t307;

    // 0x1418605f4: add rdx, rcx
    rdx = t308;

    // 0x1418605f7: imul rdx, rsi
    rdx = t309;

    // 0x1418605fb: add rax, r10
    rax = t310;

    // 0x1418605fe: add rax, rdx
    rax = t311;

    // 0x141860619: xor rdx, r15
    rdx = t312;

    // 0x14186061c: sub rdi, rdx
    rdi = t313;

    // 0x141860629: add rax, rdi
    rax = t314;

    // 0x14186062c: imul rax, rsi
    rax = t315;

    // 0x141860637: add rdx, r10
    rdx = t316;

    // 0x14186063a: add rdx, rax
    rdx = t317;

    // 0x141860647: xor rcx, r15
    rcx = t318;

    // 0x14186064a: sub r9, rcx
    r9 = t319;

    // 0x141860657: add rax, r9
    rax = t320;

    // 0x14186065a: imul rax, rsi
    rax = t321;

    // 0x14186065e: add rcx, qword ptr [rbp - 0x10]
    rcx = t322;

    // 0x141860662: add rcx, rax
    rcx = t323;

    // 0x141860673: xor rax, r15
    rax = t324;

    // 0x141860687: add rcx, rax
    rcx = t325;

    // 0x141860698: mov rsi, r14
    rsi = v9576;

    // 0x14186069b: xor rsi, rax
    rsi = v9743;

    // 0x1418606a2: mov rcx, rsi
    rcx = v9754;

    // 0x1418606a9: mov rdi, rsi
    rdi = v9754;

    // 0x1418606c0: mov r10, r14
    r10 = v9576;

    // 0x1418606c3: xor r10, r9
    r10 = v9790;

    // 0x1418606ca: mov rcx, r10
    rcx = v9801;

    // 0x1418606d1: mov rsi, r10
    rsi = v9801;

    // 0x1418606f3: mov r10, r14
    r10 = v9576;

    // 0x1418606f6: xor r10, r9
    r10 = v9852;

    // 0x1418606fd: mov rcx, r10
    rcx = v9863;

    // 0x141860704: mov r11, r10
    r11 = v9863;

    // 0x14186073c: mov r10, r14
    r10 = v9576;

    // 0x14186073f: xor r10, rdi
    r10 = v9929;

    // 0x141860746: mov rcx, r10
    rcx = v9940;

    // 0x14186074d: mov r11, r10
    r11 = v9940;

    // 0x141860781: mov r10, r14
    r10 = v9576;

    // 0x141860784: xor r10, r9
    r10 = v10012;

    // 0x14186078b: mov rcx, r10
    rcx = v10023;

    // 0x141860792: mov r11, r10
    r11 = v10023;

    // 0x1418607d7: mov r9, rcx
    r9 = v10110;

    // 0x1418607e4: sub rdx, rax
    rdx = v10123;

    // 0x1418607f1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8953;

    // 0x1418607f5: xor rdi, rsi
    rdi = t326;

    // 0x1418607f8: imul rdi, rsi
    rdi = t327;

    // 0x1418607fc: mov rcx, rdi
    rcx = v10144;

    // 0x1418607ff: shr rcx, 0x3c
    rcx = t328;

    // 0x141860803: mov r10, rdi
    r10 = v10144;

    // 0x141860806: shr r10, 0x20
    r10 = t329;

    // 0x14186080a: shr r10, cl
    r10 = t330;

    // 0x14186080d: imul rdx, qword ptr [rbp - 8]
    rdx = t331;

    // 0x141860812: xor r10, rdi
    r10 = t332;

    // 0x141860815: imul r10, rsi
    r10 = t333;

    // 0x141860819: xor r10, r8
    r10 = t334;

    // 0x14186081c: mov rcx, r10
    rcx = v10188;

    // 0x14186081f: sub rcx, rax
    rcx = v10195;

    // 0x141860822: sub rcx, rdx
    rcx = t335;

    // 0x14186082f: add rsi, rcx
    rsi = t336;

    // 0x141860832: add rax, rbx
    rax = v9420;

    // 0x141860835: add rax, rdx
    rax = t337;

    // 0x141860842: add rcx, rax
    rcx = t338;

    // 0x141860845: imul rsi, qword ptr [rbp - 0x30]
    rsi = t339;

    // 0x14186084a: add rcx, rsi
    rcx = t340;

    // 0x141860851: mov ecx, r15d
    rcx = t341;

    // 0x141860854: xor cl, 0x85
    rcx = t342;

    // 0x141860857: add cl, 0xa0
    rcx = t343;

    // 0x14186085a: mov rax, r14
    rax = v9576;

    // 0x141860860: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9433;

    // 0x141860864: sub rcx, rax
    rcx = v10299;

    // 0x141860867: or r9, qword ptr [rbp - 0x38]
    r9 = v9371;

    // 0x14186086f: imul rcx, r9
    rcx = t344;

    // 0x141860873: add rcx, rax
    rcx = v10327;

    // 0x14186087a: mov rax, qword ptr [rbp - 0x20]
    rax = v9446;

    // 0x14186087e: sub rax, r13
    rax = t345;

    // 0x141860881: imul rax, r9
    rax = t346;

    // 0x141860885: add rax, r13
    rax = t347;

    // 0x14186088c: mov rax, qword ptr [rbp - 0x28]
    rax = v9459;

    // 0x141860890: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9504;

    // 0x141860894: sub rax, rcx
    rax = v10383;

    // 0x141860897: imul rax, r9
    rax = t348;

    // 0x14186089b: add rax, rcx
    rax = v10395;

    // 0x1418608a5: mov r15, qword ptr [rbp - 0x80]
    r15 = v9472;

    // 0x1418608a9: or eax, r15d
    rax = t349;

    // 0x1418608ac: lea r8d, [r14 + r15]
    r8 = t350;

    // 0x1418608b0: mov ebx, r8d
    rbx = t350;

    // 0x1418608c0: and ebx, edi
    rbx = t351;

    // 0x1418608c5: mov rcx, r14
    rcx = v9576;

    // 0x1418608d2: mov rdx, r15
    rdx = v10420;

    // 0x1418608d5: shr rdx, 0x1f
    rdx = t352;

    // 0x1418608d9: lea r11d, [rcx + rdx]
    r11 = t353;

    // 0x1418608dd: or ecx, edx
    rcx = t354;

    // 0x1418608e3: seta sil
    rsi = t355;

    // 0x1418608ec: seta al
    rax = t356;

    // 0x1418608f9: mov r13, qword ptr [rbp - 0x10]
    r13 = v9675;

    // 0x1418608fd: mov r12, qword ptr [rbp - 0x70]
    r12 = v9724;

    // 0x141860905: add r11d, esi
    r11 = t357;

    // 0x141860908: mov ebx, r11d
    rbx = t357;

    // 0x14186090b: and ebx, edi
    rbx = t358;

    // 0x14186090d: sub r11d, ecx
    r11 = t359;

    // 0x141860910: sub r11d, eax
    r11 = t360;

    // 0x141860913: and edi, r11d
    rdi = t361;

    // 0x141860916: shl r11, 0x1f
    r11 = t362;

    // 0x14186091a: or r8, r11
    r8 = v10603;

    // 0x14186091d: shr r15, 0x3e
    r15 = t363;

    // 0x141860928: or r11b, r15b
    r11 = t364;

    // 0x14186092e: seta r9b
    r9 = t365;

    // 0x141860932: add edx, esi
    rdx = t366;

    // 0x14186093a: sete dl
    rdx = t367;

    // 0x14186093d: and sil, dl
    rsi = t368;

    // 0x141860940: or sil, r9b
    rsi = t369;

    // 0x141860945: mov r12, qword ptr [rbp - 0x58]
    r12 = v8273;

    // 0x141860949: mov r9, qword ptr [rbp - 0x48]
    r9 = v10253;

    // 0x141860951: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10331;

    // 0x14186095a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10364;

    // 0x141860963: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10399;

    // 0x14186096c: seta dl
    rdx = t370;

    // 0x14186096f: add ecx, eax
    rcx = t371;

    // 0x141860971: neg ecx
    rcx = t372;

    // 0x141860979: sete cl
    rcx = t373;

    // 0x14186097c: add r14b, r15b
    r14 = t364;

    // 0x14186097f: add r14b, sil
    r14 = t374;

    // 0x141860982: and al, cl
    rax = t375;

    // 0x141860984: or al, dl
    rax = t376;

    // 0x141860986: add al, r11b
    rax = t377;

    // 0x141860989: sub r14b, al
    r14 = t378;

    // 0x141860996: and rax, r8
    rax = t379;

    // 0x141860999: movzx ecx, r14b
    rcx = t380;

    // 0x14186099d: shl rcx, 0x3e
    rcx = t381;

    // 0x1418609a1: or rax, rcx
    rax = t382;

    // 0x1418609a4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8953;

    // 0x1418609a8: sub rcx, rax
    rcx = t383;

    // 0x1418609ab: mov rdx, qword ptr [rbp - 8]
    rdx = v10309;

    // 0x1418609af: imul rcx, rdx
    rcx = t384;

    // 0x1418609b3: add rcx, rax
    rcx = t385;

    // 0x1418609be: mov rax, qword ptr [rbp - 0x98]
    rax = v9405;

    // 0x1418609cd: mov rax, qword ptr [rbp - 0x90]
    rax = v9489;

    // 0x1418609d4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10093;

    // 0x1418609d8: sub rax, rcx
    rax = v10894;

    // 0x1418609db: imul rax, rdx
    rax = t386;

    // 0x1418609df: add rax, rcx
    rax = v10906;

    // 0x1418609f4: xor rax, qword ptr [rbp - 0x50]
    rax = t387;

    // 0x141860a02: add rcx, rax
    rcx = t388;

    // 0x141860a17: add rax, r10
    rax = t389;

    // 0x141860a1a: imul rax, qword ptr [rbp - 0x30]
    rax = t390;

    // 0x141860a1f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9420;

    // 0x141860a23: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9485;

    // 0x141860a2a: add rdx, rsi
    rdx = t391;

    // 0x141860a37: add rcx, rdx
    rcx = t392;

    // 0x141860a3a: add rcx, rax
    rcx = t393;

    // 0x141860a4f: imul rax, qword ptr [rbp - 0x38]
    rax = t394;

    // 0x141860a54: add rax, rsi
    rax = t395;

    // 0x141860a61: add rcx, rax
    rcx = t396;

    // 0x141860a64: add rcx, r9
    rcx = t397;

    // 0x141860a6e: pop rbp
    rbp = v8913;

    // 0x1404706e8: mov rsp, r12
    rsp = v10690;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10705;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10718;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10731;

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
    r9 = v10862;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10881;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8367;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8404;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8439;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8517;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10910;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11078;

    // 0x14014ff7b: mov rax, rcx
    rax = v11072;

    // 0x14014ff88: mov r10, rsi
    r10 = v11206;

    // 0x14014ff8b: imul r10, r8
    r10 = t398;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11214;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t399;

    // 0x14014ff96: mov rcx, r10
    rcx = v11214;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t400;

    // 0x14014ff9d: shr rbx, cl
    rbx = t401;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11128;

    // 0x14014ffa3: xor rbx, r10
    rbx = t402;

    // 0x14014ffa6: imul rbx, r8
    rbx = t403;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t404;

    // 0x14014ffad: shl rax, 0x30
    rax = t405;

    // 0x14014ffb1: or rax, r9
    rax = t406;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t407;

    // 0x14014ffc9: neg rcx
    rcx = t408;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t409;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t410;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t411;

    // 0x14014fff8: imul rdx, rbx
    rdx = t412;

    // 0x140150003: sub r9, rdx
    r9 = t413;

    // 0x140150006: mov rdx, rax
    rdx = v11270;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t414;
    *(uint8_t*)0x7fff001fee4e = t415;
    *(uint8_t*)0x7fff001fee4d = t416;
    *(uint8_t*)0x7fff001fee4c = t417;
    *(uint8_t*)0x7fff001fee4b = t418;
    *(uint8_t*)0x7fff001fee4a = t419;
    *(uint8_t*)0x7fff001fee49 = t420;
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
    *(uint8_t*)0x7fff001fee77 = t421;
    *(uint8_t*)0x7fff001fee76 = t422;
    *(uint8_t*)0x7fff001fee75 = t423;
    *(uint8_t*)0x7fff001fee74 = t424;
    *(uint8_t*)0x7fff001fee73 = t425;
    *(uint8_t*)0x7fff001fee72 = t426;
    *(uint8_t*)0x7fff001fee71 = t427;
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
    *(uint8_t*)0x7fff001fee97 = t428;
    *(uint8_t*)0x7fff001fee96 = t429;
    *(uint8_t*)0x7fff001fee95 = t430;
    *(uint8_t*)0x7fff001fee94 = t431;
    *(uint8_t*)0x7fff001fee93 = t432;
    *(uint8_t*)0x7fff001fee92 = t433;
    *(uint8_t*)0x7fff001fee91 = t434;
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
    *(uint8_t*)0x7fff001feecf = t435;
    *(uint8_t*)0x7fff001feece = t436;
    *(uint8_t*)0x7fff001feecd = t437;
    *(uint8_t*)0x7fff001feecc = t438;
    *(uint8_t*)0x7fff001feecb = t439;
    *(uint8_t*)0x7fff001feeca = t440;
    *(uint8_t*)0x7fff001feec9 = t441;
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
    *(uint8_t*)0x7fff001fee27 = t442;
    *(uint8_t*)0x7fff001fee26 = t443;
    *(uint8_t*)0x7fff001fee25 = t444;
    *(uint8_t*)0x7fff001fee24 = t445;
    *(uint8_t*)0x7fff001fee23 = t446;
    *(uint8_t*)0x7fff001fee22 = t447;
    *(uint8_t*)0x7fff001fee21 = t448;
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
    *(uint8_t*)0x7fff001fef2f = t449;
    *(uint8_t*)0x7fff001fef2e = t450;
    *(uint8_t*)0x7fff001fef2d = t451;
    *(uint8_t*)0x7fff001fef2c = t452;
    *(uint8_t*)0x7fff001fef2b = t453;
    *(uint8_t*)0x7fff001fef2a = t454;
    *(uint8_t*)0x7fff001fef29 = t455;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t456;
    *(uint8_t*)0x7fff001fef3e = t457;
    *(uint8_t*)0x7fff001fef3d = t458;
    *(uint8_t*)0x7fff001fef3c = t459;
    *(uint8_t*)0x7fff001fef3b = t460;
    *(uint8_t*)0x7fff001fef3a = t461;
    *(uint8_t*)0x7fff001fef39 = t462;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t463;
    *(uint8_t*)0x7fff001fef46 = t464;
    *(uint8_t*)0x7fff001fef45 = t465;
    *(uint8_t*)0x7fff001fef44 = t466;
    *(uint8_t*)0x7fff001fef43 = t467;
    *(uint8_t*)0x7fff001fef42 = t468;
    *(uint8_t*)0x7fff001fef41 = t469;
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
    *(uint8_t*)0x7fff001fef67 = t470;
    *(uint8_t*)0x7fff001fef66 = t471;
    *(uint8_t*)0x7fff001fef65 = t472;
    *(uint8_t*)0x7fff001fef64 = t473;
    *(uint8_t*)0x7fff001fef63 = t474;
    *(uint8_t*)0x7fff001fef62 = t475;
    *(uint8_t*)0x7fff001fef61 = t476;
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
    *(uint8_t*)0x7fff001fef97 = t477;
    *(uint8_t*)0x7fff001fef96 = t478;
    *(uint8_t*)0x7fff001fef95 = t479;
    *(uint8_t*)0x7fff001fef94 = t480;
    *(uint8_t*)0x7fff001fef93 = t481;
    *(uint8_t*)0x7fff001fef92 = t482;
    *(uint8_t*)0x7fff001fef91 = t483;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t484;
    *(uint8_t*)0x7fff001fef9e = t485;
    *(uint8_t*)0x7fff001fef9d = t486;
    *(uint8_t*)0x7fff001fef9c = t487;
    *(uint8_t*)0x7fff001fef9b = t488;
    *(uint8_t*)0x7fff001fef9a = t489;
    *(uint8_t*)0x7fff001fef99 = t490;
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
    *(uint8_t*)0x7fff001fefb7 = t491;
    *(uint8_t*)0x7fff001fefb6 = t492;
    *(uint8_t*)0x7fff001fefb5 = t493;
    *(uint8_t*)0x7fff001fefb4 = t494;
    *(uint8_t*)0x7fff001fefb3 = t495;
    *(uint8_t*)0x7fff001fefb2 = t496;
    *(uint8_t*)0x7fff001fefb1 = t497;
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

    // 0x1403bc315: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422e4bca: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422e4bdb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406e6938: push rbp
    *(uint8_t*)0x7fff001fee37 = t470;
    *(uint8_t*)0x7fff001fee36 = t471;
    *(uint8_t*)0x7fff001fee35 = t472;
    *(uint8_t*)0x7fff001fee34 = t473;
    *(uint8_t*)0x7fff001fee33 = t474;
    *(uint8_t*)0x7fff001fee32 = t475;
    *(uint8_t*)0x7fff001fee31 = t476;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406e6968: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2112dc63bd4aacc7;

    // 0x1406e697b: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2112dc63bd4aacc8;

    // 0x1406e6981: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x1406e69a2: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2848;

    // 0x1406e6a18: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3000;

    // 0x1406e6a2c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e6a41: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2796;

    // 0x1406e6a6a: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3026;

    // 0x1406e6a7b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e6ac3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e6ad3: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3228;

    // 0x1406e6ae4: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2798;

    // 0x1406e6b0e: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x1406e6b61: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v3295;

    // 0x1406e6b6b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3413;

    // 0x1406e6b73: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t498;
    *(uint8_t*)0x7fff001fecfe = t499;
    *(uint8_t*)0x7fff001fecfd = t500;
    *(uint8_t*)0x7fff001fecfc = t501;
    *(uint8_t*)0x7fff001fecfb = t502;
    *(uint8_t*)0x7fff001fecfa = t503;
    *(uint8_t*)0x7fff001fecf9 = t504;
    *(uint64_t*)0x7fff001fecf8 = v3426;

    // 0x1406e6b7e: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t505;
    *(uint8_t*)0x7fff001fecf6 = t506;
    *(uint8_t*)0x7fff001fecf5 = t507;
    *(uint8_t*)0x7fff001fecf4 = t508;
    *(uint8_t*)0x7fff001fecf3 = t509;
    *(uint8_t*)0x7fff001fecf2 = t510;
    *(uint8_t*)0x7fff001fecf1 = t511;
    *(uint64_t*)0x7fff001fecf0 = v3439;

    // 0x1406e6b89: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3452;

    // 0x1406e6b91: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t512;
    *(uint8_t*)0x7fff001fed8e = t513;
    *(uint8_t*)0x7fff001fed8d = t514;
    *(uint8_t*)0x7fff001fed8c = t515;
    *(uint8_t*)0x7fff001fed8b = t516;
    *(uint8_t*)0x7fff001fed8a = t517;
    *(uint8_t*)0x7fff001fed89 = t518;
    *(uint64_t*)0x7fff001fed88 = v3465;

    // 0x1406e6b9f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3478;

    // 0x1406e6bad: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t519;
    *(uint8_t*)0x7fff001fecee = t520;
    *(uint8_t*)0x7fff001feced = t521;
    *(uint8_t*)0x7fff001fecec = t522;
    *(uint8_t*)0x7fff001feceb = t523;
    *(uint8_t*)0x7fff001fecea = t524;
    *(uint8_t*)0x7fff001fece9 = t525;
    *(uint64_t*)0x7fff001fece8 = v3491;

    // 0x1406e6bbb: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t526;
    *(uint8_t*)0x7fff001fed86 = t527;
    *(uint8_t*)0x7fff001fed85 = t528;
    *(uint8_t*)0x7fff001fed84 = t529;
    *(uint8_t*)0x7fff001fed83 = t530;
    *(uint8_t*)0x7fff001fed82 = t531;
    *(uint8_t*)0x7fff001fed81 = t532;
    *(uint64_t*)0x7fff001fed80 = v3504;

    // 0x1406e6bc9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t533;
    *(uint8_t*)0x7fff001fed5e = t534;
    *(uint8_t*)0x7fff001fed5d = t535;
    *(uint8_t*)0x7fff001fed5c = t536;
    *(uint8_t*)0x7fff001fed5b = t537;
    *(uint8_t*)0x7fff001fed5a = t538;
    *(uint8_t*)0x7fff001fed59 = t539;
    *(uint64_t*)0x7fff001fed58 = v3517;

    // 0x1406e6bd7: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t540;
    *(uint8_t*)0x7fff001fecc6 = t541;
    *(uint8_t*)0x7fff001fecc5 = t542;
    *(uint8_t*)0x7fff001fecc4 = t543;
    *(uint8_t*)0x7fff001fecc3 = t544;
    *(uint8_t*)0x7fff001fecc2 = t545;
    *(uint8_t*)0x7fff001fecc1 = t546;
    *(uint64_t*)0x7fff001fecc0 = v3530;

    // 0x1406e6be5: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t547;
    *(uint8_t*)0x7fff001fecbe = t548;
    *(uint8_t*)0x7fff001fecbd = t549;
    *(uint8_t*)0x7fff001fecbc = t550;
    *(uint8_t*)0x7fff001fecbb = t551;
    *(uint8_t*)0x7fff001fecba = t552;
    *(uint8_t*)0x7fff001fecb9 = t553;
    *(uint64_t*)0x7fff001fecb8 = v3543;

    // 0x1406e6bf8: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3558;

    // 0x1406e6c0e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3584;

    // 0x1406e6c64: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v3693;

    // 0x1406e6c7c: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x63;
    *(uint8_t*)0x7fff001fecce = 0x3d;
    *(uint8_t*)0x7fff001feccd = 0xca;
    *(uint8_t*)0x7fff001feccc = 0x68;
    *(uint8_t*)0x7fff001feccb = 0x3e;
    *(uint8_t*)0x7fff001fecca = 0xd8;
    *(uint8_t*)0x7fff001fecc9 = 0xd9;
    *(uint64_t*)0x7fff001fecc8 = v3719;

    // 0x1406e6c90: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xaf;
    *(uint8_t*)0x7fff001fed66 = 0x89;
    *(uint8_t*)0x7fff001fed65 = 0xab;
    *(uint8_t*)0x7fff001fed64 = 0xe5;
    *(uint8_t*)0x7fff001fed63 = 0xdd;
    *(uint8_t*)0x7fff001fed62 = 0x23;
    *(uint8_t*)0x7fff001fed61 = 0xd4;
    *(uint64_t*)0x7fff001fed60 = v3740;

    // 0x1406e6c9a: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t554;
    *(uint8_t*)0x7fff001fecd6 = t555;
    *(uint8_t*)0x7fff001fecd5 = t556;
    *(uint8_t*)0x7fff001fecd4 = t557;
    *(uint8_t*)0x7fff001fecd3 = t558;
    *(uint8_t*)0x7fff001fecd2 = t559;
    *(uint8_t*)0x7fff001fecd1 = t560;
    *(uint64_t*)0x7fff001fecd0 = v3759;

    // 0x1406e6cce: cmp rax, r8
    *(bytes<0>*)<sym> = v3801;

    // 0x1406e6d07: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3880;

    // 0x1406e6d3d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3625;

    // 0x1406e6d79: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4020;

    // 0x1406e6d81: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4033;

    // 0x1406e6d9f: mov qword ptr [rcx + r15], rax
    *(uint64_t*)0x7fff001fed48 = v4033;

    // 0x1406e6e07: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0xe;
    *(uint8_t*)0x7fff001fed0b = 0x4b;
    *(uint8_t*)0x7fff001fed0a = 0xbb;
    *(uint8_t*)0x7fff001fed09 = 0x7;
    *(uint64_t*)0x7fff001fed08 = v4175;

    // 0x1406e6e0e: mov qword ptr [rcx + r15], rsi
    *(uint64_t*)0x7fff001fed48 = v4175;

    // 0x1406e6e19: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0xaf;
    *(uint8_t*)0x7fff001fecde = 0x89;
    *(uint8_t*)0x7fff001fecdd = 0xab;
    *(uint8_t*)0x7fff001fecdc = 0xe5;
    *(uint8_t*)0x7fff001fecdb = 0xdd;
    *(uint8_t*)0x7fff001fecda = 0x23;
    *(uint8_t*)0x7fff001fecd9 = 0xd4;
    *(uint64_t*)0x7fff001fecd8 = v4204;

    // 0x1406e6e29: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4227;

    // 0x1406e6e33: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0xe;
    *(uint8_t*)0x7fff001fed13 = 0x4b;
    *(uint8_t*)0x7fff001fed12 = 0xbb;
    *(uint8_t*)0x7fff001fed11 = 0x7;
    *(uint64_t*)0x7fff001fed10 = v4245;

    // 0x1406e6e46: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e6e88: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4225;

    // 0x1406e6e99: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4375;

    // 0x1406e6ea4: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e6ea7: adc r10d, esi
    *(bytes<0>*)<sym> = t561;

    // 0x1406e6f48: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t562;
    *(uint8_t*)0x7fff001fedae = t563;
    *(uint8_t*)0x7fff001fedad = t564;
    *(uint8_t*)0x7fff001fedac = t565;
    *(uint8_t*)0x7fff001fedab = t566;
    *(uint8_t*)0x7fff001fedaa = t567;
    *(uint8_t*)0x7fff001feda9 = t568;
    *(uint64_t*)0x7fff001feda8 = v4529;

    // 0x1406e6fad: and eax, r8d
    *(bytes<0>*)<sym> = t569;

    // 0x1406e6fb3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t570;
    *(uint8_t*)0x7fff001fee1e = t571;
    *(uint8_t*)0x7fff001fee1d = t572;
    *(uint8_t*)0x7fff001fee1c = t573;
    *(uint8_t*)0x7fff001fee1b = t574;
    *(uint8_t*)0x7fff001fee1a = t575;
    *(uint8_t*)0x7fff001fee19 = t576;
    *(uint64_t*)0x7fff001fee18 = v4717;

    // 0x1406e7004: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0xe;
    *(uint8_t*)0x7fff001fed7b = 0x4b;
    *(uint8_t*)0x7fff001fed7a = 0xbb;
    *(uint8_t*)0x7fff001fed79 = 0x7;
    *(uint64_t*)0x7fff001fed78 = v4810;

    // 0x1406e7039: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4854;

    // 0x1406e7062: cmp rax, 1
    *(bytes<0>*)<sym> = 0x1ffffffbff;

    // 0x1406e7070: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xffffffee4bbb077a;

    // 0x1406e70e5: cmp r8, rax
    *(bytes<0>*)<sym> = 0x39dd8a6cd1cfec46;

    // 0x1406e70eb: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1406e7124: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v5025;

    // 0x1406e7134: cmp r8, rax
    *(bytes<0>*)<sym> = 0x470d71ab53e4843e;

    // 0x1406e713a: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5203;

    // 0x1406e717f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x99eeb0b409b1a626;

    // 0x1406e718a: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1406e71a7: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5342;

    // 0x1406e7213: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t577;
    *(uint8_t*)0x7fff001fee26 = t578;
    *(uint8_t*)0x7fff001fee25 = t579;
    *(uint8_t*)0x7fff001fee24 = t580;
    *(uint8_t*)0x7fff001fee23 = t581;
    *(uint8_t*)0x7fff001fee22 = t582;
    *(uint8_t*)0x7fff001fee21 = t583;
    *(uint64_t*)0x7fff001fee20 = v5488;

    // 0x1406e721e: mov eax, edx
    *(bytes<0>*)<sym> = t584;

    // 0x1406e724b: lea r8d, [rdx + r12]
    *(bytes<0>*)<sym> = t585;

    // 0x1406e726b: mov ecx, r12d
    *(bytes<0>*)<sym> = t585;

    // 0x1406e726e: and ecx, r9d
    *(bytes<0>*)<sym> = t586;

    // 0x1406e7271: and eax, r9d
    *(bytes<0>*)<sym> = t587;

    // 0x1406e7274: and r8d, r9d
    *(bytes<0>*)<sym> = t587;

    // 0x1406e7285: lea r13d, [r11 + r15]
    *(bytes<0>*)<sym> = t588;

    // 0x1406e7289: and r15d, r9d
    *(bytes<0>*)<sym> = t589;

    // 0x1406e728e: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e7296: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e72a2: and ecx, r9d
    *(bytes<0>*)<sym> = t590;

    // 0x1406e72ab: and r9d, r13d
    *(bytes<0>*)<sym> = t591;

    // 0x1406e72d0: cmp r15d, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x1406e72da: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e72eb: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e72f5: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e731c: movzx eax, r13b
    *(bytes<0>*)<sym> = t593;
    *(bytes<0>*)<sym> = t594;

    // 0x1406e7367: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t595;
    *(uint8_t*)0x7fff001fed2e = t596;
    *(uint8_t*)0x7fff001fed2d = t597;
    *(uint8_t*)0x7fff001fed2c = t598;
    *(uint8_t*)0x7fff001fed2b = t599;
    *(uint8_t*)0x7fff001fed2a = t600;
    *(uint8_t*)0x7fff001fed29 = t601;
    *(uint64_t*)0x7fff001fed28 = v5958;

    // 0x1406e7397: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001fed4f = t602;
    *(uint8_t*)0x7fff001fed4e = t603;
    *(uint8_t*)0x7fff001fed4d = t604;
    *(uint8_t*)0x7fff001fed4c = t605;
    *(uint8_t*)0x7fff001fed4b = t606;
    *(uint8_t*)0x7fff001fed4a = t607;
    *(uint8_t*)0x7fff001fed49 = t608;
    *(uint64_t*)0x7fff001fed48 = v6053;

    // 0x1406e74c3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa7d1fe7ac412c264;

    // 0x1406e74d0: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6421;

    // 0x1406e74e3: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6447;

    // 0x1406e7553: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t609;
    *(uint8_t*)0x7fff001fedae = t610;
    *(uint8_t*)0x7fff001fedad = t611;
    *(uint8_t*)0x7fff001fedac = t612;
    *(uint8_t*)0x7fff001fedab = t613;
    *(uint8_t*)0x7fff001fedaa = t614;
    *(uint8_t*)0x7fff001feda9 = t615;
    *(uint64_t*)0x7fff001feda8 = v6580;

    // 0x1406e759d: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t616;
    *(uint8_t*)0x7fff001fed36 = t617;
    *(uint8_t*)0x7fff001fed35 = t618;
    *(uint8_t*)0x7fff001fed34 = t619;
    *(uint8_t*)0x7fff001fed33 = t620;
    *(uint8_t*)0x7fff001fed32 = t621;
    *(uint8_t*)0x7fff001fed31 = t622;
    *(uint64_t*)0x7fff001fed30 = v6669;

    // 0x1406e7605: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t623;
    *(uint8_t*)0x7fff001fed3e = t624;
    *(uint8_t*)0x7fff001fed3d = t625;
    *(uint8_t*)0x7fff001fed3c = t626;
    *(uint8_t*)0x7fff001fed3b = t627;
    *(uint8_t*)0x7fff001fed3a = t628;
    *(uint8_t*)0x7fff001fed39 = t629;
    *(uint64_t*)0x7fff001fed38 = v6787;

    // 0x1406e7626: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t630;
    *(uint8_t*)0x7fff001fed46 = t631;
    *(uint8_t*)0x7fff001fed45 = t632;
    *(uint8_t*)0x7fff001fed44 = t633;
    *(uint8_t*)0x7fff001fed43 = t634;
    *(uint8_t*)0x7fff001fed42 = t635;
    *(uint8_t*)0x7fff001fed41 = t636;
    *(uint64_t*)0x7fff001fed40 = v6825;

    // 0x1406e764c: and r12d, r15d
    *(bytes<0>*)<sym> = t637;

    // 0x1406e7656: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t638;
    *(uint8_t*)0x7fff001fee1e = t639;
    *(uint8_t*)0x7fff001fee1d = t640;
    *(uint8_t*)0x7fff001fee1c = t641;
    *(uint8_t*)0x7fff001fee1b = t642;
    *(uint8_t*)0x7fff001fee1a = t643;
    *(uint8_t*)0x7fff001fee19 = t644;
    *(uint64_t*)0x7fff001fee18 = v6881;

    // 0x1406e7696: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t645;
    *(uint8_t*)0x7fff001fedc6 = t646;
    *(uint8_t*)0x7fff001fedc5 = t647;
    *(uint8_t*)0x7fff001fedc4 = t648;
    *(uint8_t*)0x7fff001fedc3 = t649;
    *(uint8_t*)0x7fff001fedc2 = t650;
    *(uint8_t*)0x7fff001fedc1 = t651;
    *(uint64_t*)0x7fff001fedc0 = v6979;

    // 0x1406e76f7: and r11d, r15d
    *(bytes<0>*)<sym> = t652;

    // 0x1406e76fa: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t653;
    *(uint8_t*)0x7fff001fee26 = t654;
    *(uint8_t*)0x7fff001fee25 = t655;
    *(uint8_t*)0x7fff001fee24 = t656;
    *(uint8_t*)0x7fff001fee23 = t657;
    *(uint8_t*)0x7fff001fee22 = t658;
    *(uint8_t*)0x7fff001fee21 = t659;
    *(uint64_t*)0x7fff001fee20 = v7109;

    // 0x1406e7751: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v7211;

    // 0x1406e7764: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v7255;

    // 0x1406e776f: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v7088;

    // 0x1406e77c4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t660;
    *(uint8_t*)0x7fff001feda6 = t661;
    *(uint8_t*)0x7fff001feda5 = t662;
    *(uint8_t*)0x7fff001feda4 = t663;
    *(uint8_t*)0x7fff001feda3 = t664;
    *(uint8_t*)0x7fff001feda2 = t665;
    *(uint8_t*)0x7fff001feda1 = t666;
    *(uint64_t*)0x7fff001feda0 = v7390;

    // 0x1406e77e7: movzx eax, al
    *(bytes<0>*)<sym> = t667;
    *(bytes<0>*)<sym> = t668;

    // 0x1406e77f1: and ecx, eax
    *(bytes<0>*)<sym> = t669;

    // 0x1406e77f9: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v7452;

    // 0x1406e7822: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t670;
    *(uint8_t*)0x7fff001fee16 = t671;
    *(uint8_t*)0x7fff001fee15 = t672;
    *(uint8_t*)0x7fff001fee14 = t673;
    *(uint8_t*)0x7fff001fee13 = t674;
    *(uint8_t*)0x7fff001fee12 = t675;
    *(uint8_t*)0x7fff001fee11 = t676;
    *(uint64_t*)0x7fff001fee10 = v7522;

    // 0x1406e7852: cmp rdx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e785c: cmp r13, qword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = v7583;

    // 0x1406e78d1: mov qword ptr [rdx], r11
    *(uint8_t*)0x7fff001fee47 = t677;
    *(uint8_t*)0x7fff001fee46 = t678;
    *(uint8_t*)0x7fff001fee45 = t679;
    *(uint8_t*)0x7fff001fee44 = t680;
    *(uint8_t*)0x7fff001fee43 = t681;
    *(uint8_t*)0x7fff001fee42 = t682;
    *(uint8_t*)0x7fff001fee41 = t683;
    *(uint64_t*)0x7fff001fee40 = v7398;

    // 0x1406e78d8: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t684;
    *(uint8_t*)0x7fff001fee4e = t685;
    *(uint8_t*)0x7fff001fee4d = t686;
    *(uint8_t*)0x7fff001fee4c = t687;
    *(uint8_t*)0x7fff001fee4b = t688;
    *(uint8_t*)0x7fff001fee4a = t689;
    *(uint8_t*)0x7fff001fee49 = t690;
    *(uint64_t*)0x7fff001fee48 = v7744;

    // 0x1406e78dc: mov qword ptr [rdx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t691;
    *(uint8_t*)0x7fff001fee76 = t692;
    *(uint8_t*)0x7fff001fee75 = t693;
    *(uint8_t*)0x7fff001fee74 = t694;
    *(uint8_t*)0x7fff001fee73 = t695;
    *(uint8_t*)0x7fff001fee72 = t696;
    *(uint8_t*)0x7fff001fee71 = t697;
    *(uint64_t*)0x7fff001fee70 = v7679;

    // 0x1406e78ec: movzx esi, sil
    *(bytes<0>*)<sym> = t698;
    *(bytes<0>*)<sym> = t699;

    // 0x1406e78f0: and esi, eax
    *(bytes<0>*)<sym> = t700;

    // 0x1406e78fd: movzx eax, dl
    *(bytes<0>*)<sym> = t701;
    *(bytes<0>*)<sym> = t702;

    // 0x1406e7900: and eax, esi
    *(bytes<0>*)<sym> = t703;

    // 0x1406e7905: or eax, r13d
    *(bytes<0>*)<sym> = t704;

    // 0x1406e790f: mov qword ptr [r9 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t705;
    *(uint8_t*)0x7fff001fee96 = t706;
    *(uint8_t*)0x7fff001fee95 = t707;
    *(uint8_t*)0x7fff001fee94 = t708;
    *(uint8_t*)0x7fff001fee93 = t709;
    *(uint8_t*)0x7fff001fee92 = t710;
    *(uint8_t*)0x7fff001fee91 = t711;
    *(uint64_t*)0x7fff001fee90 = v7847;

    // 0x1406e792e: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t712;
    *(uint8_t*)0x7fff001fef2e = t713;
    *(uint8_t*)0x7fff001fef2d = t714;
    *(uint8_t*)0x7fff001fef2c = t715;
    *(uint8_t*)0x7fff001fef2b = t716;
    *(uint8_t*)0x7fff001fef2a = t717;
    *(uint8_t*)0x7fff001fef29 = t718;
    *(uint64_t*)0x7fff001fef28 = v7884;

    // 0x1406e79a5: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7991;

    // 0x1406e79c1: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t719;
    *(uint8_t*)0x7fff001fedbe = t720;
    *(uint8_t*)0x7fff001fedbd = t721;
    *(uint8_t*)0x7fff001fedbc = t722;
    *(uint8_t*)0x7fff001fedbb = t723;
    *(uint8_t*)0x7fff001fedba = t724;
    *(uint8_t*)0x7fff001fedb9 = t725;
    *(uint64_t*)0x7fff001fedb8 = v8026;

    // 0x1406e79df: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t726;
    *(uint8_t*)0x7fff001fee1e = t727;
    *(uint8_t*)0x7fff001fee1d = t728;
    *(uint8_t*)0x7fff001fee1c = t729;
    *(uint8_t*)0x7fff001fee1b = t730;
    *(uint8_t*)0x7fff001fee1a = t731;
    *(uint8_t*)0x7fff001fee19 = t732;
    *(uint64_t*)0x7fff001fee18 = v8068;

    // 0x1406e79e9: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v7882;

    // 0x1406e7a18: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8157;

    // 0x1406e7a66: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t733;
    *(uint8_t*)0x7fff001fef36 = t734;
    *(uint8_t*)0x7fff001fef35 = t735;
    *(uint8_t*)0x7fff001fef34 = t736;
    *(uint8_t*)0x7fff001fef33 = t737;
    *(uint8_t*)0x7fff001fef32 = t738;
    *(uint8_t*)0x7fff001fef31 = t739;
    *(uint64_t*)0x7fff001fef30 = v8265;

    // 0x1406e7add: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t740;
    *(uint8_t*)0x7fff001fef3e = t741;
    *(uint8_t*)0x7fff001fef3d = t742;
    *(uint8_t*)0x7fff001fef3c = t743;
    *(uint8_t*)0x7fff001fef3b = t744;
    *(uint8_t*)0x7fff001fef3a = t745;
    *(uint8_t*)0x7fff001fef39 = t746;
    *(uint64_t*)0x7fff001fef38 = v8367;

    // 0x1406e7b01: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t747;
    *(uint8_t*)0x7fff001fef46 = t748;
    *(uint8_t*)0x7fff001fef45 = t749;
    *(uint8_t*)0x7fff001fef44 = t750;
    *(uint8_t*)0x7fff001fef43 = t751;
    *(uint8_t*)0x7fff001fef42 = t752;
    *(uint8_t*)0x7fff001fef41 = t753;
    *(uint64_t*)0x7fff001fef40 = v8404;

    // 0x1406e7b2c: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t754;
    *(uint8_t*)0x7fff001fef66 = t755;
    *(uint8_t*)0x7fff001fef65 = t756;
    *(uint8_t*)0x7fff001fef64 = t757;
    *(uint8_t*)0x7fff001fef63 = t758;
    *(uint8_t*)0x7fff001fef62 = t759;
    *(uint8_t*)0x7fff001fef61 = t760;
    *(uint64_t*)0x7fff001fef60 = v8439;

    // 0x1406e7b73: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t761;
    *(uint8_t*)0x7fff001fef96 = t762;
    *(uint8_t*)0x7fff001fef95 = t763;
    *(uint8_t*)0x7fff001fef94 = t764;
    *(uint8_t*)0x7fff001fef93 = t765;
    *(uint8_t*)0x7fff001fef92 = t766;
    *(uint8_t*)0x7fff001fef91 = t767;
    *(uint64_t*)0x7fff001fef90 = v8517;

    // 0x1406e7bd7: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t768;
    *(uint8_t*)0x7fff001fefb6 = t769;
    *(uint8_t*)0x7fff001fefb5 = t770;
    *(uint8_t*)0x7fff001fefb4 = t771;
    *(uint8_t*)0x7fff001fefb3 = t772;
    *(uint8_t*)0x7fff001fefb2 = t773;
    *(uint8_t*)0x7fff001fefb1 = t774;
    *(uint64_t*)0x7fff001fefb0 = v8650;

    // 0x1406e7c17: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t775;
    *(uint8_t*)0x7fff001fefde = t776;
    *(uint8_t*)0x7fff001fefdd = t777;
    *(uint8_t*)0x7fff001fefdc = t778;
    *(uint8_t*)0x7fff001fefdb = t779;
    *(uint8_t*)0x7fff001fefda = t780;
    *(uint8_t*)0x7fff001fefd9 = t781;
    *(uint64_t*)0x7fff001fefd8 = v8731;

    // 0x1406e7c30: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t782;
    *(uint8_t*)0x7fff001fefe6 = t783;
    *(uint8_t*)0x7fff001fefe5 = t784;
    *(uint8_t*)0x7fff001fefe4 = t785;
    *(uint8_t*)0x7fff001fefe3 = t786;
    *(uint8_t*)0x7fff001fefe2 = t787;
    *(uint8_t*)0x7fff001fefe1 = t788;
    *(uint64_t*)0x7fff001fefe0 = v8760;

    // 0x1418603c6: push rbp
    *(uint8_t*)0x7fff001fee37 = t789;
    *(uint8_t*)0x7fff001fee36 = t790;
    *(uint8_t*)0x7fff001fee35 = t791;
    *(uint8_t*)0x7fff001fee34 = t792;
    *(uint8_t*)0x7fff001fee33 = t793;
    *(uint8_t*)0x7fff001fee32 = t794;
    *(uint8_t*)0x7fff001fee31 = t795;
    *(uint64_t*)0x7fff001fee30 = v8913;

    // 0x1418603d9: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8940;

    // 0x141860406: cmp r15, rcx
    *(bytes<0>*)<sym> = t796;

    // 0x1418604a9: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t797;
    *(uint8_t*)0x7fff001fedf6 = t798;
    *(uint8_t*)0x7fff001fedf5 = t799;
    *(uint8_t*)0x7fff001fedf4 = t800;
    *(uint8_t*)0x7fff001fedf3 = t801;
    *(uint8_t*)0x7fff001fedf2 = t802;
    *(uint8_t*)0x7fff001fedf1 = t803;
    *(uint64_t*)0x7fff001fedf0 = v8953;

    // 0x1418604cb: mov ecx, r15d
    *(bytes<0>*)<sym> = t804;

    // 0x1418604ce: and ecx, esi
    *(bytes<0>*)<sym> = t805;

    // 0x1418604d3: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t806;
    *(uint8_t*)0x7fff001fee2e = t807;
    *(uint8_t*)0x7fff001fee2d = t808;
    *(uint8_t*)0x7fff001fee2c = t809;
    *(uint8_t*)0x7fff001fee2b = t810;
    *(uint8_t*)0x7fff001fee2a = t811;
    *(uint8_t*)0x7fff001fee29 = t812;
    *(uint64_t*)0x7fff001fee28 = v9217;

    // 0x141860519: mov ecx, esi
    *(bytes<0>*)<sym> = t813;

    // 0x14186052e: cmp rbx, rdx
    *(bytes<0>*)<sym> = t814;

    // 0x141860539: movzx ecx, cl
    *(bytes<0>*)<sym> = t815;
    *(bytes<0>*)<sym> = t816;

    // 0x14186053c: and edx, ecx
    *(bytes<0>*)<sym> = t817;

    // 0x14186053e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t818;
    *(uint8_t*)0x7fff001fee06 = t819;
    *(uint8_t*)0x7fff001fee05 = t820;
    *(uint8_t*)0x7fff001fee04 = t821;
    *(uint8_t*)0x7fff001fee03 = t822;
    *(uint8_t*)0x7fff001fee02 = t823;
    *(uint8_t*)0x7fff001fee01 = t824;
    *(uint64_t*)0x7fff001fee00 = v9353;

    // 0x141860545: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t825;
    *(uint8_t*)0x7fff001fedfe = t826;
    *(uint8_t*)0x7fff001fedfd = t827;
    *(uint8_t*)0x7fff001fedfc = t828;
    *(uint8_t*)0x7fff001fedfb = t829;
    *(uint8_t*)0x7fff001fedfa = t830;
    *(uint8_t*)0x7fff001fedf9 = t831;
    *(uint64_t*)0x7fff001fedf8 = v9371;

    // 0x14186056d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t832;
    *(uint8_t*)0x7fff001fed9e = t833;
    *(uint8_t*)0x7fff001fed9d = t834;
    *(uint8_t*)0x7fff001fed9c = t835;
    *(uint8_t*)0x7fff001fed9b = t836;
    *(uint8_t*)0x7fff001fed9a = t837;
    *(uint8_t*)0x7fff001fed99 = t838;
    *(uint64_t*)0x7fff001fed98 = v9405;

    // 0x141860578: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t839;
    *(uint8_t*)0x7fff001fedd6 = t840;
    *(uint8_t*)0x7fff001fedd5 = t841;
    *(uint8_t*)0x7fff001fedd4 = t842;
    *(uint8_t*)0x7fff001fedd3 = t843;
    *(uint8_t*)0x7fff001fedd2 = t844;
    *(uint8_t*)0x7fff001fedd1 = t845;
    *(uint64_t*)0x7fff001fedd0 = v9420;

    // 0x141860581: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t846;
    *(uint8_t*)0x7fff001fee1e = t847;
    *(uint8_t*)0x7fff001fee1d = t848;
    *(uint8_t*)0x7fff001fee1c = t849;
    *(uint8_t*)0x7fff001fee1b = t850;
    *(uint8_t*)0x7fff001fee1a = t851;
    *(uint8_t*)0x7fff001fee19 = t852;
    *(uint64_t*)0x7fff001fee18 = v9433;

    // 0x14186058a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t853;
    *(uint8_t*)0x7fff001fee16 = t854;
    *(uint8_t*)0x7fff001fee15 = t855;
    *(uint8_t*)0x7fff001fee14 = t856;
    *(uint8_t*)0x7fff001fee13 = t857;
    *(uint8_t*)0x7fff001fee12 = t858;
    *(uint8_t*)0x7fff001fee11 = t859;
    *(uint64_t*)0x7fff001fee10 = v9446;

    // 0x141860593: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t860;
    *(uint8_t*)0x7fff001fee0e = t861;
    *(uint8_t*)0x7fff001fee0d = t862;
    *(uint8_t*)0x7fff001fee0c = t863;
    *(uint8_t*)0x7fff001fee0b = t864;
    *(uint8_t*)0x7fff001fee0a = t865;
    *(uint8_t*)0x7fff001fee09 = t866;
    *(uint64_t*)0x7fff001fee08 = v9459;

    // 0x14186059f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t867;
    *(uint8_t*)0x7fff001fedb6 = t868;
    *(uint8_t*)0x7fff001fedb5 = t869;
    *(uint8_t*)0x7fff001fedb4 = t870;
    *(uint8_t*)0x7fff001fedb3 = t871;
    *(uint8_t*)0x7fff001fedb2 = t872;
    *(uint8_t*)0x7fff001fedb1 = t873;
    *(uint64_t*)0x7fff001fedb0 = v9472;

    // 0x1418605bb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t874;
    *(uint8_t*)0x7fff001feda6 = t875;
    *(uint8_t*)0x7fff001feda5 = t876;
    *(uint8_t*)0x7fff001feda4 = t877;
    *(uint8_t*)0x7fff001feda3 = t878;
    *(uint8_t*)0x7fff001feda2 = t879;
    *(uint8_t*)0x7fff001feda1 = t880;
    *(uint64_t*)0x7fff001feda0 = v9489;

    // 0x1418605d0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9504;

    // 0x141860630: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v9485;

    // 0x141860665: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t881;
    *(uint8_t*)0x7fff001fee26 = t882;
    *(uint8_t*)0x7fff001fee25 = t883;
    *(uint8_t*)0x7fff001fee24 = t884;
    *(uint8_t*)0x7fff001fee23 = t885;
    *(uint8_t*)0x7fff001fee22 = t886;
    *(uint8_t*)0x7fff001fee21 = t887;
    *(uint64_t*)0x7fff001fee20 = v9675;

    // 0x141860676: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t888;
    *(uint8_t*)0x7fff001fede6 = t889;
    *(uint8_t*)0x7fff001fede5 = t890;
    *(uint8_t*)0x7fff001fede4 = t891;
    *(uint8_t*)0x7fff001fede3 = t892;
    *(uint8_t*)0x7fff001fede2 = t893;
    *(uint8_t*)0x7fff001fede1 = t894;
    *(uint64_t*)0x7fff001fede0 = v8955;

    // 0x14186068a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t895;
    *(uint8_t*)0x7fff001fedc6 = t896;
    *(uint8_t*)0x7fff001fedc5 = t897;
    *(uint8_t*)0x7fff001fedc4 = t898;
    *(uint8_t*)0x7fff001fedc3 = t899;
    *(uint8_t*)0x7fff001fedc2 = t900;
    *(uint8_t*)0x7fff001fedc1 = t901;
    *(uint64_t*)0x7fff001fedc0 = v9724;

    // 0x1418607b0: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v8273;

    // 0x1418607b4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7e8e2d2705d0ec6c;

    // 0x1418607c5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10093;

    // 0x14186084d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t902;
    *(uint8_t*)0x7fff001fedee = t903;
    *(uint8_t*)0x7fff001feded = t904;
    *(uint8_t*)0x7fff001fedec = t905;
    *(uint8_t*)0x7fff001fedeb = t906;
    *(uint8_t*)0x7fff001fedea = t907;
    *(uint8_t*)0x7fff001fede9 = t908;
    *(uint64_t*)0x7fff001fede8 = v10253;

    // 0x141860851: mov ecx, r15d
    *(bytes<0>*)<sym> = t804;

    // 0x14186086b: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t909;
    *(uint8_t*)0x7fff001fee2e = t910;
    *(uint8_t*)0x7fff001fee2d = t911;
    *(uint8_t*)0x7fff001fee2c = t912;
    *(uint8_t*)0x7fff001fee2b = t913;
    *(uint8_t*)0x7fff001fee2a = t914;
    *(uint8_t*)0x7fff001fee29 = t915;
    *(uint64_t*)0x7fff001fee28 = v10309;

    // 0x141860876: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t916;
    *(uint8_t*)0x7fff001fee1e = t917;
    *(uint8_t*)0x7fff001fee1d = t918;
    *(uint8_t*)0x7fff001fee1c = t919;
    *(uint8_t*)0x7fff001fee1b = t920;
    *(uint8_t*)0x7fff001fee1a = t921;
    *(uint8_t*)0x7fff001fee19 = t922;
    *(uint64_t*)0x7fff001fee18 = v10331;

    // 0x141860888: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t923;
    *(uint8_t*)0x7fff001fee16 = t924;
    *(uint8_t*)0x7fff001fee15 = t925;
    *(uint8_t*)0x7fff001fee14 = t926;
    *(uint8_t*)0x7fff001fee13 = t927;
    *(uint8_t*)0x7fff001fee12 = t928;
    *(uint8_t*)0x7fff001fee11 = t929;
    *(uint64_t*)0x7fff001fee10 = v10364;

    // 0x14186089e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t930;
    *(uint8_t*)0x7fff001fee0e = t931;
    *(uint8_t*)0x7fff001fee0d = t932;
    *(uint8_t*)0x7fff001fee0c = t933;
    *(uint8_t*)0x7fff001fee0b = t934;
    *(uint8_t*)0x7fff001fee0a = t935;
    *(uint8_t*)0x7fff001fee09 = t936;
    *(uint64_t*)0x7fff001fee08 = v10399;

    // 0x1418608a9: or eax, r15d
    *(bytes<0>*)<sym> = t937;

    // 0x1418608ac: lea r8d, [r14 + r15]
    *(bytes<0>*)<sym> = t937;

    // 0x1418608c0: and ebx, edi
    *(bytes<0>*)<sym> = t938;

    // 0x1418608d9: lea r11d, [rcx + rdx]
    *(bytes<0>*)<sym> = t939;

    // 0x1418608dd: or ecx, edx
    *(bytes<0>*)<sym> = t939;

    // 0x1418608e1: cmp eax, ebx
    *(bytes<0>*)<sym> = t940;

    // 0x1418608e9: cmp r8d, ebx
    *(bytes<0>*)<sym> = t940;

    // 0x141860901: mov qword ptr [rbx + r13], r12
    *(uint8_t*)0x7fff001ff00f = t941;
    *(uint8_t*)0x7fff001ff00e = t942;
    *(uint8_t*)0x7fff001ff00d = t943;
    *(uint8_t*)0x7fff001ff00c = t944;
    *(uint8_t*)0x7fff001ff00b = t945;
    *(uint8_t*)0x7fff001ff00a = t946;
    *(uint8_t*)0x7fff001ff009 = t947;
    *(uint64_t*)0x7fff001ff008 = v10545;

    // 0x141860905: add r11d, esi
    *(bytes<0>*)<sym> = t948;

    // 0x14186090b: and ebx, edi
    *(bytes<0>*)<sym> = t949;

    // 0x14186090d: sub r11d, ecx
    *(bytes<0>*)<sym> = t950;

    // 0x141860910: sub r11d, eax
    *(bytes<0>*)<sym> = t951;

    // 0x141860913: and edi, r11d
    *(bytes<0>*)<sym> = t952;

    // 0x14186092b: cmp r9d, ebx
    *(bytes<0>*)<sym> = t953;

    // 0x141860932: add edx, esi
    *(bytes<0>*)<sym> = t954;

    // 0x141860934: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t955;

    // 0x141860943: cmp edi, ebx
    *(bytes<0>*)<sym> = t956;

    // 0x14186094d: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t957;
    *(uint8_t*)0x7fff001fee46 = t958;
    *(uint8_t*)0x7fff001fee45 = t959;
    *(uint8_t*)0x7fff001fee44 = t960;
    *(uint8_t*)0x7fff001fee43 = t961;
    *(uint8_t*)0x7fff001fee42 = t962;
    *(uint8_t*)0x7fff001fee41 = t963;
    *(uint64_t*)0x7fff001fee40 = v10692;

    // 0x141860955: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t964;
    *(uint8_t*)0x7fff001fee4e = t965;
    *(uint8_t*)0x7fff001fee4d = t966;
    *(uint8_t*)0x7fff001fee4c = t967;
    *(uint8_t*)0x7fff001fee4b = t968;
    *(uint8_t*)0x7fff001fee4a = t969;
    *(uint8_t*)0x7fff001fee49 = t970;
    *(uint64_t*)0x7fff001fee48 = v10705;

    // 0x14186095e: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t971;
    *(uint8_t*)0x7fff001fee76 = t972;
    *(uint8_t*)0x7fff001fee75 = t973;
    *(uint8_t*)0x7fff001fee74 = t974;
    *(uint8_t*)0x7fff001fee73 = t975;
    *(uint8_t*)0x7fff001fee72 = t976;
    *(uint8_t*)0x7fff001fee71 = t977;
    *(uint64_t*)0x7fff001fee70 = v10718;

    // 0x141860967: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t978;
    *(uint8_t*)0x7fff001fee96 = t979;
    *(uint8_t*)0x7fff001fee95 = t980;
    *(uint8_t*)0x7fff001fee94 = t981;
    *(uint8_t*)0x7fff001fee93 = t982;
    *(uint8_t*)0x7fff001fee92 = t983;
    *(uint8_t*)0x7fff001fee91 = t984;
    *(uint64_t*)0x7fff001fee90 = v10731;

    // 0x14186096f: add ecx, eax
    *(bytes<0>*)<sym> = t985;

    // 0x141860971: neg ecx
    *(bytes<0>*)<sym> = t986;

    // 0x141860973: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t987;

    // 0x141860999: movzx ecx, r14b
    *(bytes<0>*)<sym> = t988;
    *(bytes<0>*)<sym> = t989;

    // 0x1418609b6: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t990;
    *(uint8_t*)0x7fff001fef2e = t991;
    *(uint8_t*)0x7fff001fef2d = t992;
    *(uint8_t*)0x7fff001fef2c = t993;
    *(uint8_t*)0x7fff001fef2b = t994;
    *(uint8_t*)0x7fff001fef2a = t995;
    *(uint8_t*)0x7fff001fef29 = t996;
    *(uint64_t*)0x7fff001fef28 = v10862;

    // 0x1418609c5: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t997;
    *(uint8_t*)0x7fff001fef36 = t998;
    *(uint8_t*)0x7fff001fef35 = t999;
    *(uint8_t*)0x7fff001fef34 = t1000;
    *(uint8_t*)0x7fff001fef33 = t1001;
    *(uint8_t*)0x7fff001fef32 = t1002;
    *(uint8_t*)0x7fff001fef31 = t1003;
    *(uint64_t*)0x7fff001fef30 = v10881;

    // 0x1418609e2: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1004;
    *(uint8_t*)0x7fff001fefb6 = t1005;
    *(uint8_t*)0x7fff001fefb5 = t1006;
    *(uint8_t*)0x7fff001fefb4 = t1007;
    *(uint8_t*)0x7fff001fefb3 = t1008;
    *(uint8_t*)0x7fff001fefb2 = t1009;
    *(uint8_t*)0x7fff001fefb1 = t1010;
    *(uint64_t*)0x7fff001fefb0 = v10910;

    // 0x141860a05: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1011;
    *(uint8_t*)0x7fff001fefde = t1012;
    *(uint8_t*)0x7fff001fefdd = t1013;
    *(uint8_t*)0x7fff001fefdc = t1014;
    *(uint8_t*)0x7fff001fefdb = t1015;
    *(uint8_t*)0x7fff001fefda = t1016;
    *(uint8_t*)0x7fff001fefd9 = t1017;
    *(uint64_t*)0x7fff001fefd8 = v10940;

    // 0x141860a3d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1018;
    *(uint8_t*)0x7fff001fefe6 = t1019;
    *(uint8_t*)0x7fff001fefe5 = t1020;
    *(uint8_t*)0x7fff001fefe4 = t1021;
    *(uint8_t*)0x7fff001fefe3 = t1022;
    *(uint8_t*)0x7fff001fefe2 = t1023;
    *(uint8_t*)0x7fff001fefe1 = t1024;
    *(uint64_t*)0x7fff001fefe0 = v10995;

    // 0x1404706eb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1404706f0;

    // 0x1404706f8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1404706fc;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1025;
    *(uint8_t*)0x7fff001feff6 = t1026;
    *(uint8_t*)0x7fff001feff5 = t1027;
    *(uint8_t*)0x7fff001feff4 = t1028;
    *(uint8_t*)0x7fff001feff3 = t1029;
    *(uint8_t*)0x7fff001feff2 = t1030;
    *(uint8_t*)0x7fff001feff1 = t1031;
    *(uint64_t*)0x7fff001feff0 = v11084;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1032;
    *(uint8_t*)0x7fff001fefee = t1033;
    *(uint8_t*)0x7fff001fefed = t1034;
    *(uint8_t*)0x7fff001fefec = t1035;
    *(uint8_t*)0x7fff001fefeb = t1036;
    *(uint8_t*)0x7fff001fefea = t1037;
    *(uint8_t*)0x7fff001fefe9 = t1038;
    *(uint64_t*)0x7fff001fefe8 = v11092;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1039;
    *(uint8_t*)0x7fff001fefe6 = t1040;
    *(uint8_t*)0x7fff001fefe5 = t1041;
    *(uint8_t*)0x7fff001fefe4 = t1042;
    *(uint8_t*)0x7fff001fefe3 = t1043;
    *(uint8_t*)0x7fff001fefe2 = t1044;
    *(uint8_t*)0x7fff001fefe1 = t1045;
    *(uint64_t*)0x7fff001fefe0 = v11124;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1046;
    *(uint8_t*)0x7fff001fefde = t1047;
    *(uint8_t*)0x7fff001fefdd = t1048;
    *(uint8_t*)0x7fff001fefdc = t1049;
    *(uint8_t*)0x7fff001fefdb = t1050;
    *(uint8_t*)0x7fff001fefda = t1051;
    *(uint8_t*)0x7fff001fefd9 = t1052;
    *(uint64_t*)0x7fff001fefd8 = v11122;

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
    *(uint8_t*)0x0 = t1053;
    *(uint8_t*)0x0 = t1053;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1057;
    *(uint8_t*)0x0 = t1057;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;
```
