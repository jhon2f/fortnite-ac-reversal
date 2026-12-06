# Devirtualized pseudocode — chain driver_1403ce111

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ce111` |
| seed | `0xc07692be6a9be7e` |
| insns_emulated | `4000` |
| expected_insns | `1893` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142181f69` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3625 |
| raw mem_writes | 2864 |
| stmts after lifting | 6489 |
| constant-only writes before fold | 4186 |
| constant-only writes after fold  | 4186 |
| byte-stores coalesced | 301 |
| stmts killed by DCE | 3167 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xcadb59d0193383bd
   r12 = 0x7b5ce814216203e9
   r13 = 0xf8e175cffdb0eb61
   rsp = 0x7fff001feb50
   rip = 0x142181f6c
```

## CSE common sub-expressions

```
    t1 = (v3925 - v3927)
    t2 = (v3929 + v3918)
    t3 = (v3945 + v3937)
    t4 = (v4655 + v4647)
    t5 = (v3848 + v4740)
    t6 = (v4730 - v4740)
    t7 = (v4760 + v4752)
    t8 = (v6328 ^ v6324)
    t9 = (v6330 * v6324)
   t10 = (v6341 >> 0x3c)
   t11 = (v6350 >> 0x20)
   t12 = (v6352 >> (zext<64>(extract<7:0>(v6343)) & 0x3f))
   t13 = (v6359 ^ v6337)
   t14 = (v6375 ^ v6373)
   t15 = (v6377 * v6373)
   t16 = (v6388 >> 0x3c)
   t17 = (v6397 >> 0x20)
   t18 = (v6399 >> (zext<64>(extract<7:0>(v6390)) & 0x3f))
   t19 = (v6366 * v6324)
   t20 = (v6406 ^ v6384)
   t21 = (v6417 * v6373)
   t22 = (v6413 ^ v6424)
   t23 = (v6437 ^ v6435)
   t24 = (v6441 * v6435)
   t25 = (v6452 >> 0x3c)
   t26 = (v6461 >> 0x20)
   t27 = (v6463 >> (zext<64>(extract<7:0>(v6454)) & 0x3f))
   t28 = (v6477 ^ v6428)
   t29 = (v6470 ^ v6448)
   t30 = (v6486 * v6435)
   t31 = (v6493 ^ v6424)
   t32 = (v6504 ^ v6497)
   t33 = (v6506 | v6479)
   t34 = (v6522 ^ v6520)
   t35 = (v6524 * v6520)
   t36 = (v6535 >> 0x3c)
   t37 = (v6544 >> 0x20)
   t38 = (v6546 >> (zext<64>(extract<7:0>(v6537)) & 0x3f))
   t39 = (v6553 ^ v6531)
   t40 = (v6560 * v6520)
   t41 = (v6567 ^ v6424)
   t42 = (v6578 ^ v6571)
   t43 = (v6580 | v6513)
   t44 = concat(0x0, ((v6599 == 0) ? 0x1 : 0x0))
   t45 = (v6609 ^ v6605)
   t46 = (v6611 * v6605)
   t47 = (v6622 >> 0x3c)
   t48 = (v6631 >> 0x20)
   t49 = (v6633 >> (zext<64>(extract<7:0>(v6624)) & 0x3f))
   t50 = zext<?>(v6647)
   t51 = (v6640 ^ v6618)
   t52 = (v6668 * v6605)
   t53 = (v6681 ^ v6679)
   t54 = (v6685 * v6679)
   t55 = (v6696 >> 0x3c)
   t56 = (v6705 >> 0x20)
   t57 = (v6707 >> (zext<64>(extract<7:0>(v6698)) & 0x3f))
   t58 = (v6714 ^ v6692)
   t59 = (v6721 * v6679)
   t60 = (v6675 ^ v6728)
   t61 = (v6739 ^ v6732)
   t62 = (v6607 ^ v6748)
   t63 = (v6750 * v6748)
   t64 = (v6761 >> 0x3c)
   t65 = (v6770 >> 0x20)
   t66 = (v6772 >> (zext<64>(extract<7:0>(v6763)) & 0x3f))
   t67 = (v6779 ^ v6757)
   t68 = (v6786 * v6748)
   t69 = (v6793 ^ v6728)
   t70 = (v6806 ^ v6804)
   t71 = (v6810 * v6804)
   t72 = (v6821 >> 0x3c)
   t73 = (v6830 >> 0x20)
   t74 = (v6832 >> (zext<64>(extract<7:0>(v6823)) & 0x3f))
   t75 = (v6846 ^ v6797)
   t76 = (v6848 | v6741)
   t77 = (v6839 ^ v6817)
   t78 = (v6862 * v6804)
   t79 = (v6869 ^ v6728)
   t80 = (v6880 ^ v6873)
   t81 = (v6882 | v6855)
   t82 = concat(0x0, ((v6983 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v6989)
   t84 = (v7012 ^ v7010)
   t85 = (v7014 * v7010)
   t86 = (v7025 >> 0x3c)
   t87 = (v7034 >> 0x20)
   t88 = (v7036 >> (zext<64>(extract<7:0>(v7027)) & 0x3f))
   t89 = (v7043 ^ v7021)
   t90 = (v7050 * v7010)
   t91 = (v7057 ^ v6728)
   t92 = (v7061 - v7068)
   t93 = (v7118 + v7070)
   t94 = (v7120 * v6997)
   t95 = (v7068 + v7190)
   t96 = (v7493 - v7485)
   t97 = (v7458 - v7485)
   t98 = (v7507 - v7503)
   t99 = (v7523 + v7515)
  t100 = (v7503 + v7655)
  t101 = (v7485 + v7891)
  t102 = (v7901 - v7893)
  t103 = (v7190 + v6961)
  t104 = (v7977 - v7969)
  t105 = (v7996 - v7503)
  t106 = (v8004 - v7655)
  t107 = (v8012 - v8049)
  t108 = (v8061 + v8053)
  t109 = (v7969 + v4194)
  t110 = (v8071 + v7891)
  t111 = (v8079 + v8049)
  t112 = (v8095 + v8087)
  t113 = (v8097 + v8125)
  t114 = zext<?>(v8405)
  t115 = zext<?>(v8436)
  t116 = zext<?>(v8446)
  t117 = zext<?>(v8454)
  t118 = zext<?>(v8464)
  t119 = concat(0x0, (((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v8489)
  t121 = zext<?>(v8494)
  t122 = concat(0x0, (((~(v8511) & ~(v8515)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v8519)
  t124 = zext<?>(v8522)
  t125 = zext<?>(v8533)
  t126 = zext<?>(v8541)
  t127 = zext<?>(v8549)
  t128 = zext<?>(v8559)
  t129 = concat(extract<63:8>(v8455), ((v8572 == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, ((((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0) & ((v8572 == 1) ? 0x1 : 0x0)))
  t131 = concat(extract<63:8>(v8455), (((~(v8585) & ~(v8589)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v8612)
  t133 = concat(extract<63:8>(v8613), (extract<7:0>((v8560 + v8610)) + ((((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0) & ((v8572 == 1) ? 0x1 : 0x0))))
  t134 = concat(0x0, ((((~(v8511) & ~(v8515)) == 1) ? 0x1 : 0x0) | (((~(v8585) & ~(v8589)) == 1) ? 0x1 : 0x0)))
  t135 = concat(extract<63:8>(v8613), ((extract<7:0>((v8560 + v8610)) + ((((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0) & ((v8572 == 1) ? 0x1 : 0x0))) + ((((~(v8511) & ~(v8515)) == 1) ? 0x1 : 0x0) | (((~(v8585) & ~(v8589)) == 1) ? 0x1 : 0x0))))
  t136 = concat(extract<63:8>(v8613), (((extract<7:0>((v8560 + v8610)) + ((((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0) & ((v8572 == 1) ? 0x1 : 0x0))) + ((((~(v8511) & ~(v8515)) == 1) ? 0x1 : 0x0) | (((~(v8585) & ~(v8589)) == 1) ? 0x1 : 0x0))) + 0x2))
  t137 = zext<?>(v8647)
  t138 = zext<?>(v8650)
  t139 = zext<?>(v8660)
  t140 = zext<?>(v8710)
  t141 = (v8806 * v8804)
  t142 = zext<?>(v8828)
  t143 = zext<?>(v8831)
  t144 = zext<?>(v8857)
  t145 = concat(0x0, (((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v8911)
  t147 = zext<?>(v8920)
  t148 = zext<?>(v8929)
  t149 = zext<?>(v8937)
  t150 = zext<?>(v8945)
  t151 = concat(0x0, (0x3 + extract<7:0>(v8559)))
  t152 = concat(0x7fff001fec, (((~(v8970) & ~(v8974)) == 1) ? 0x1 : 0x0))
  t153 = concat(0x7f, ((v8983 == 1) ? 0x1 : 0x0))
  t154 = concat(0x0, ((((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0) & ((v8983 == 1) ? 0x1 : 0x0)))
  t155 = concat(0x0, (((((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0) & ((v8983 == 1) ? 0x1 : 0x0)) | (((~(v8970) & ~(v8974)) == 1) ? 0x1 : 0x0)))
  t156 = concat(0x0, ((((((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0) & ((v8983 == 1) ? 0x1 : 0x0)) | (((~(v8970) & ~(v8974)) == 1) ? 0x1 : 0x0)) + (0x3 + extract<7:0>(v8559))))
  t157 = zext<?>(v9011)
  t158 = zext<?>(v9020)
  t159 = zext<?>(v9023)
  t160 = zext<?>(v9031)
  t161 = (v9032 * v8804)
  t162 = (v9043 * v8711)
  t163 = (v9039 + v9045)
  t164 = (v9049 * v6648)
  t165 = (v8808 + v9057)
  t166 = (v9045 - v9057)
  t167 = (v9069 + v9131)
  t168 = (v9131 & v9135)
  t169 = (v9148 + v9144)
  t170 = (v9158 + v9069)
  t171 = (v9150 + v9069)
  t172 = (v9069 + v9098)
  t173 = (v9061 + v9184)
  t174 = (v9133 - v9184)
  t175 = (v9160 - v9184)
  t176 = (v9168 - v9184)
  t177 = (v9220 | v6990)
  t178 = (v9222 * v9196)
  t179 = (v9204 - v9229)
  t180 = (v9212 - v9229)
  t181 = (v9229 + v9241)
  t182 = (v9245 - v9241)
  t183 = (v9188 + v9253)
  t184 = (v9196 - v9253)
  t185 = (v9269 + v9285)
  t186 = (v9277 - v9285)
  t187 = (v9305 + v9289)
  t188 = (v9762 * v9768)
  t189 = (v9770 + v9758)
  t190 = (v9774 * v6648)
  t191 = (v9764 + v9782)
  t192 = (v9758 - v9782)
  t193 = (v9794 + v9815)
  t194 = (v9786 + v9819)
  t195 = (v9831 * v9768)
  t196 = (v9794 + v9768)
  t197 = (v9837 - v9819)
  t198 = (v9847 * v9849)
  t199 = (v9833 + v9794)
  t200 = (v9855 - v9819)
  t201 = (v9863 - v9851)
  t202 = (v9851 + v9879)
  t203 = (v9823 + v9883)
  t204 = (v9925 + v9794)
  t205 = (v9981 + v9794)
  t206 = (v9933 - v9819)
  t207 = (v9988 - v9819)
  t208 = (v9996 - v9851)
  t209 = (v10004 - v9851)
  t210 = (v10012 - v9879)
  t211 = (v10020 - v9879)
  t212 = (v9839 - v9883)
  t213 = (v9885 + v10054)
  t214 = (v10036 - v10054)
  t215 = (v10044 - v10054)
  t216 = (v10058 + v10084)
  t217 = (v10074 - v10084)
  t218 = (v10106 + v10088)
  t219 = (v10228 + v9815)
  t220 = (v10230 + v10224)
  t221 = (v10248 + v10256)
  t222 = (v10288 - v10281)
  t223 = (v10298 + v10290)
  t224 = (v10404 * v10417)
  t225 = (v10415 + v10425)
  t226 = -(v10429)
  t227 = (v10425 + v10453)
  t228 = (v10417 - v10457)
  t229 = (v10429 + v10453)
  t230 = (v10475 - v10453)
  t231 = (v10489 - v10453)
  t232 = (v10497 + v10515)
  t233 = (v10527 - v10515)
  t234 = (v10507 - v10515)
  t235 = (v10519 + v10545)
  t236 = (v10537 - v10545)
  t237 = (v10565 + v10549)
  t238 = (v10641 * v10643)
  t239 = (v10655 * v10649)
  t240 = (v10657 + v10645)
  t241 = (v10649 * v10639)
  t242 = (v10653 * v10643)
  t243 = (v10677 * v10643)
  t244 = (v10683 + v10669)
  t245 = (v10679 + v10669)
  t246 = (v10661 + v10707)
  t247 = (v10699 - v10707)
  t248 = (v10727 + v10711)
  t249 = (v11594 * v11596)
  t250 = (v11586 + v11596)
  t251 = (v11596 & v11604)
  t252 = (v11632 + v11606)
  t253 = (v11598 + v11586)
  t254 = (v11634 + v11586)
  t255 = (v11602 - v11702)
  t256 = (v11714 * v6990)
  t257 = (v11652 - v11702)
  t258 = (v11720 - v11716)
  t259 = (v11686 - v11702)
  t260 = (v11740 - v11716)
  t261 = (v11748 - v11736)
  t262 = (v11764 - v11716)
  t263 = (v11772 - v11736)
  t264 = (v11736 + v11716)
  t265 = (v11706 - v11788)
  t266 = (v11804 + v11788)
  t267 = (v11832 - v11828)
  t268 = (v11812 - v11828)
  t269 = (v11820 + v11828)
  t270 = (v11842 - v11858)
  t271 = (v11850 + v11858)
  t272 = (v11870 + v11880)
  t273 = (v12260 * v6990)
  t274 = (v12254 - v12268)
  t275 = (v12280 + v12272)
  t276 = (v12272 - v12290)
  t277 = (v12302 + v12294)
  t278 = (v12294 - v12312)
  t279 = (v12324 + v12316)
  t280 = (v12316 - v12334)
  t281 = (v12348 + v12346)
  t282 = (v12362 + v12268)
  t283 = (v12370 + v12290)
  t284 = (v12378 + v12312)
  t285 = (v12386 + v12334)
  t286 = (v12394 + v12358)
  t287 = (v12410 + v12402)
  t288 = (v12412 + v8129)
  t289 = zext<?>(v12467)
  t290 = (v12663 * v12468)
  t291 = (v12665 + v11470)
  t292 = (v12807 - v12541)
  t293 = (v13439 + v13432)
  t294 = (v13455 + v13447)
  t295 = (v13560 ^ v13558)
  t296 = (v13562 * v13558)
  t297 = (v13573 >> 0x3c)
  t298 = (v13582 >> 0x20)
  t299 = (v13584 >> (zext<64>(extract<7:0>(v13575)) & 0x3f))
  t300 = (v13591 ^ v13569)
  t301 = (v13623 * v13558)
  t302 = (v13636 ^ v13634)
  t303 = (v13638 * v13634)
  t304 = (v13649 >> 0x3c)
  t305 = (v13658 >> 0x20)
  t306 = (v13660 >> (zext<64>(extract<7:0>(v13651)) & 0x3f))
  t307 = (v13676 ^ v13674)
  t308 = (v13678 * v13674)
  t309 = (v13689 >> 0x3c)
  t310 = (v13698 >> 0x20)
  t311 = (v13700 >> (zext<64>(extract<7:0>(v13691)) & 0x3f))
  t312 = (v13667 ^ v13645)
  t313 = (v13714 * v13634)
  t314 = (v13707 ^ v13685)
  t315 = (v13725 * v13674)
  t316 = (v13721 ^ v13630)
  t317 = (v13754 + v13736)
  t318 = (v13732 ^ v13630)
  t319 = (v13771 ^ v13764)
  t320 = concat(0x0, ((v13785 == 0) ? 0x1 : 0x0))
  t321 = (v13813 ^ v13800)
  t322 = (v13815 * v13800)
  t323 = (v13826 >> 0x3c)
  t324 = (v13835 >> 0x20)
  t325 = (v13837 >> (zext<64>(extract<7:0>(v13828)) & 0x3f))
  t326 = (v13844 ^ v13822)
  t327 = (v13851 * v13800)
  t328 = (v13858 ^ v13630)
  t329 = (v13869 ^ v13862)
  t330 = concat(0x0, ((v13883 == 0) ? 0x1 : 0x0))
  t331 = (v13878 | v13780)
  t332 = concat(0x0, ((v13910 == 1) ? 0x1 : 0x0))
  t333 = (v12701 ^ v13914)
  t334 = (v13916 * v13914)
  t335 = (v13927 >> 0x3c)
  t336 = (v13936 >> 0x20)
  t337 = (v13938 >> (zext<64>(extract<7:0>(v13929)) & 0x3f))
  t338 = (v13945 ^ v13923)
  t339 = (v13952 * v13914)
  t340 = (v13959 ^ v13630)
  t341 = concat(0x0, ((v13985 == 0) ? 0x1 : 0x0))
  t342 = concat(0x0, ((v13985 == 1) ? 0x1 : 0x0))
  t343 = zext<?>(v14004)
  t344 = (v13756 * v14005)
  t345 = (v14058 - v14023)
  t346 = (v14068 + v14023)
  t347 = (v17993 - v14072)
  t348 = (v18007 ^ v18003)
  t349 = (v18009 * v18003)
  t350 = (v18020 >> 0x3c)
  t351 = (v18029 >> 0x20)
  t352 = (v18031 >> (zext<64>(extract<7:0>(v18022)) & 0x3f))
  t353 = (v18045 + v17995)
  t354 = (v18038 ^ v18016)
  t355 = (v18066 * v18003)
  t356 = (v18079 ^ v18077)
  t357 = (v18081 * v18077)
  t358 = (v18092 >> 0x3c)
  t359 = (v18101 >> 0x20)
  t360 = (v18103 >> (zext<64>(extract<7:0>(v18094)) & 0x3f))
  t361 = (v18110 ^ v18088)
  t362 = (v18117 * v18077)
  t363 = (v18124 ^ v18073)
  t364 = (v18135 ^ v18128)
  t365 = (v18159 ^ v18157)
  t366 = (v18163 * v18157)
  t367 = (v18174 >> 0x3c)
  t368 = (v18183 >> 0x20)
  t369 = (v18185 >> (zext<64>(extract<7:0>(v18176)) & 0x3f))
  t370 = (v18192 ^ v18170)
  t371 = (v18199 * v18157)
  t372 = (v18206 ^ v18073)
  t373 = (v18217 ^ v18210)
  t374 = concat(0x0, ((v18231 == 1) ? 0x1 : 0x0))
  t375 = (v18244 ^ v18242)
  t376 = (v18246 * v18242)
  t377 = (v18257 >> 0x3c)
  t378 = (v18266 >> 0x20)
  t379 = (v18268 >> (zext<64>(extract<7:0>(v18259)) & 0x3f))
  t380 = (v18275 ^ v18253)
  t381 = (v18282 * v18242)
  t382 = (v18289 ^ v18073)
  t383 = (v18300 ^ v18293)
  t384 = (v18226 | v18144)
  t385 = (v18320 | v18302)
  t386 = concat(extract<63:8>(v18073), ((v18332 == 0) ? 0x1 : 0x0))
  t387 = concat(extract<63:8>(v18073), (((v18332 == 0) ? 0x1 : 0x0) & v13111))
  t388 = (v19287 ^ v19283)
  t389 = (v19289 * v19283)
  t390 = (v19300 >> 0x3c)
  t391 = (v19309 >> 0x20)
  t392 = (v19311 >> (zext<64>(extract<7:0>(v19302)) & 0x3f))
  t393 = (v19327 ^ v19325)
  t394 = (v19331 * v19325)
  t395 = (v19342 >> 0x3c)
  t396 = (v19351 >> 0x20)
  t397 = (v19353 >> (zext<64>(extract<7:0>(v19344)) & 0x3f))
  t398 = (v19318 ^ v19296)
  t399 = (v19367 * v19283)
  t400 = (v19360 ^ v19338)
  t401 = (v19378 * v19325)
  t402 = (v19374 ^ v19385)
  t403 = (v19396 ^ v19389)
  t404 = (v19407 ^ v19405)
  t405 = (v19409 * v19405)
  t406 = (v19420 >> 0x3c)
  t407 = (v19429 >> 0x20)
  t408 = (v19431 >> (zext<64>(extract<7:0>(v19422)) & 0x3f))
  t409 = (v19438 ^ v19416)
  t410 = (v19445 * v19405)
  t411 = (v19452 ^ v19385)
  t412 = (v19463 ^ v19456)
  t413 = (v19474 ^ v19472)
  t414 = (v19476 * v19472)
  t415 = (v19487 >> 0x3c)
  t416 = (v19496 >> 0x20)
  t417 = (v19498 >> (zext<64>(extract<7:0>(v19489)) & 0x3f))
  t418 = (v19465 | v19398)
  t419 = (v19505 ^ v19483)
  t420 = (v19519 * v19472)
  t421 = (v19526 ^ v19385)
  t422 = (v19537 ^ v19530)
  t423 = (v19602 - v19587)
  t424 = -(v19587)
  t425 = (v19539 | v19512)
  t426 = concat(0x0, ((v19649 == 1) ? 0x1 : 0x0))
  t427 = (v19668 ^ v19666)
  t428 = (v19670 * v19666)
  t429 = (v19681 >> 0x3c)
  t430 = (v19690 >> 0x20)
  t431 = (v19692 >> (zext<64>(extract<7:0>(v19683)) & 0x3f))
  t432 = (v19699 ^ v19677)
  t433 = (v19706 * v19666)
  t434 = (v19713 ^ v19385)
  t435 = (v19735 - v19585)
  t436 = (v19745 - v19633)
  t437 = (v19761 + v19753)
  t438 = zext<?>(v19771)
  t439 = zext<?>(v19774)
  t440 = (v19763 * v19775)
  t441 = (v19633 + v19782)
  t442 = (v19612 - v19788)
  t443 = (v19798 + v19790)
  t444 = (v20164 - v20171)
  t445 = (v20183 - v19633)
  t446 = (v20191 - v19782)
  t447 = (v20199 - v20082)
  t448 = (v20215 + v20207)
  t449 = (v20171 + v12688)
  t450 = (v20233 + v19788)
  t451 = (v20241 + v20082)
  t452 = (v20259 + v20257)
  t453 = (v20312 | v13885)
  t454 = (v20321 | v20314)
  t455 = (v20323 | v19786)
  t456 = (v20394 | v20365)
  t457 = (v20426 * v20408)
  t458 = (v20474 + v20428)
  t459 = (v20476 * v12701)
  t460 = zext<?>(v21829)
  t461 = zext<?>(v21837)
  t462 = (v21876 | v18137)
  t463 = concat(0x0, ((v21883 == 1) ? 0x1 : 0x0))
  t464 = zext<?>(v21887)
  t465 = zext<?>(v21890)
  t466 = zext<?>(v21909)
  t467 = zext<?>(v21926)
  t468 = zext<?>(v21936)
  t469 = zext<?>(v21946)
  t470 = zext<?>(v21963)
  t471 = zext<?>(v21982)
  t472 = zext<?>(v21992)
  t473 = zext<?>(v22000)
  t474 = zext<?>(v22008)
  t475 = (v21819 * v22009)
  t476 = (v21809 * v22009)
  t477 = (v21727 + v22031)
  t478 = ((v21747 + v22027) + zext<?>(v22037))
  t479 = (v22102 - v22031)
  t480 = (v22110 - (v22027 + zext<?>(v22120)))
  t481 = (v22149 + v22035)
  t482 = ((v22145 + v22043) + zext<?>(v22155))
  t483 = (v22191 * v20408)
  t484 = (v22197 + v22193)
  t485 = (v22199 * v12742)
  t486 = (v22222 * v22224)
  t487 = (v22232 * v22224)
  t488 = (v22238 * v22234)
  t489 = (v22240 + v22226)
  t490 = (v22252 * v22224)
  t491 = (v22258 * v22234)
  t492 = (v22260 + v22254)
  t493 = (v22272 | v19786)
  t494 = (v22264 * v22281)
  t495 = (v22288 + v22244)
  t496 = (v22324 * v22326)
  t497 = (v22328 - v22332)
  t498 = (v22334 * v22230)
  t499 = (v22326 - v22332)
  t500 = (v22332 + v22342)
  t501 = (v22346 - v22342)
  t502 = (v22362 * v22292)
  t503 = (v22370 + v22354)
  t504 = (v22393 * v22395)
  t505 = (v22401 * v22397)
  t506 = (v22407 * v22397)
  t507 = (v22432 - v22395)
  t508 = (v22424 + v22434)
  t509 = (v22403 + v22395)
  t510 = (v22726 + v22734)
  t511 = extract<63:56>(v2048)
  t512 = extract<55:48>(v2048)
  t513 = extract<47:40>(v2048)
  t514 = extract<39:32>(v2048)
  t515 = extract<31:24>(v2048)
  t516 = extract<23:16>(v2048)
  t517 = extract<15:8>(v2048)
  t518 = extract<63:56>(v2050)
  t519 = extract<55:48>(v2050)
  t520 = extract<47:40>(v2050)
  t521 = extract<39:32>(v2050)
  t522 = extract<31:24>(v2050)
  t523 = extract<23:16>(v2050)
  t524 = extract<15:8>(v2050)
  t525 = extract<63:56>(v2054)
  t526 = extract<55:48>(v2054)
  t527 = extract<47:40>(v2054)
  t528 = extract<39:32>(v2054)
  t529 = extract<31:24>(v2054)
  t530 = extract<23:16>(v2054)
  t531 = extract<15:8>(v2054)
  t532 = extract<63:56>(v2058)
  t533 = extract<55:48>(v2058)
  t534 = extract<47:40>(v2058)
  t535 = extract<39:32>(v2058)
  t536 = extract<31:24>(v2058)
  t537 = extract<23:16>(v2058)
  t538 = extract<15:8>(v2058)
  t539 = extract<63:56>(v2056)
  t540 = extract<55:48>(v2056)
  t541 = extract<47:40>(v2056)
  t542 = extract<39:32>(v2056)
  t543 = extract<31:24>(v2056)
  t544 = extract<23:16>(v2056)
  t545 = extract<15:8>(v2056)
  t546 = extract<63:56>(v2051)
  t547 = extract<55:48>(v2051)
  t548 = extract<47:40>(v2051)
  t549 = extract<39:32>(v2051)
  t550 = extract<31:24>(v2051)
  t551 = extract<23:16>(v2051)
  t552 = extract<15:8>(v2051)
  t553 = extract<63:56>(v2053)
  t554 = extract<55:48>(v2053)
  t555 = extract<47:40>(v2053)
  t556 = extract<39:32>(v2053)
  t557 = extract<31:24>(v2053)
  t558 = extract<23:16>(v2053)
  t559 = extract<15:8>(v2053)
  t560 = extract<63:56>(v2055)
  t561 = extract<55:48>(v2055)
  t562 = extract<47:40>(v2055)
  t563 = extract<39:32>(v2055)
  t564 = extract<31:24>(v2055)
  t565 = extract<23:16>(v2055)
  t566 = extract<15:8>(v2055)
  t567 = extract<63:56>(v2057)
  t568 = extract<55:48>(v2057)
  t569 = extract<47:40>(v2057)
  t570 = extract<39:32>(v2057)
  t571 = extract<31:24>(v2057)
  t572 = extract<23:16>(v2057)
  t573 = extract<15:8>(v2057)
  t574 = extract<63:56>(v2403)
  t575 = extract<55:48>(v2403)
  t576 = extract<47:40>(v2403)
  t577 = extract<39:32>(v2403)
  t578 = extract<31:24>(v2403)
  t579 = extract<23:16>(v2403)
  t580 = extract<15:8>(v2403)
  t581 = extract<63:56>(v2059)
  t582 = extract<55:48>(v2059)
  t583 = extract<47:40>(v2059)
  t584 = extract<39:32>(v2059)
  t585 = extract<31:24>(v2059)
  t586 = extract<23:16>(v2059)
  t587 = extract<15:8>(v2059)
  t588 = extract<63:56>(v2049)
  t589 = extract<55:48>(v2049)
  t590 = extract<47:40>(v2049)
  t591 = extract<39:32>(v2049)
  t592 = extract<31:24>(v2049)
  t593 = extract<23:16>(v2049)
  t594 = extract<15:8>(v2049)
  t595 = extract<63:56>(v4207)
  t596 = extract<55:48>(v4207)
  t597 = extract<47:40>(v4207)
  t598 = extract<39:32>(v4207)
  t599 = extract<31:24>(v4207)
  t600 = extract<23:16>(v4207)
  t601 = extract<15:8>(v4207)
  t602 = extract<63:56>(v4246)
  t603 = extract<55:48>(v4246)
  t604 = extract<47:40>(v4246)
  t605 = extract<39:32>(v4246)
  t606 = extract<31:24>(v4246)
  t607 = extract<23:16>(v4246)
  t608 = extract<15:8>(v4246)
  t609 = extract<63:56>(v4272)
  t610 = extract<55:48>(v4272)
  t611 = extract<47:40>(v4272)
  t612 = extract<39:32>(v4272)
  t613 = extract<31:24>(v4272)
  t614 = extract<23:16>(v4272)
  t615 = extract<15:8>(v4272)
  t616 = extract<63:56>(v4285)
  t617 = extract<55:48>(v4285)
  t618 = extract<47:40>(v4285)
  t619 = extract<39:32>(v4285)
  t620 = extract<31:24>(v4285)
  t621 = extract<23:16>(v4285)
  t622 = extract<15:8>(v4285)
  t623 = extract<63:56>(v4311)
  t624 = extract<55:48>(v4311)
  t625 = extract<47:40>(v4311)
  t626 = extract<39:32>(v4311)
  t627 = extract<31:24>(v4311)
  t628 = extract<23:16>(v4311)
  t629 = extract<15:8>(v4311)
  t630 = extract<63:56>(v4350)
  t631 = extract<55:48>(v4350)
  t632 = extract<47:40>(v4350)
  t633 = extract<39:32>(v4350)
  t634 = extract<31:24>(v4350)
  t635 = extract<23:16>(v4350)
  t636 = extract<15:8>(v4350)
  t637 = extract<63:56>(v4363)
  t638 = extract<55:48>(v4363)
  t639 = extract<47:40>(v4363)
  t640 = extract<39:32>(v4363)
  t641 = extract<31:24>(v4363)
  t642 = extract<23:16>(v4363)
  t643 = extract<15:8>(v4363)
  t644 = extract<63:56>(v4402)
  t645 = extract<55:48>(v4402)
  t646 = extract<47:40>(v4402)
  t647 = extract<39:32>(v4402)
  t648 = extract<31:24>(v4402)
  t649 = extract<23:16>(v4402)
  t650 = extract<15:8>(v4402)
  t651 = (extract<31:0>(v6603) & 0x1)
  t652 = extract<63:56>(v6648)
  t653 = extract<55:48>(v6648)
  t654 = extract<47:40>(v6648)
  t655 = extract<39:32>(v6648)
  t656 = extract<31:24>(v6647)
  t657 = extract<23:16>(v6647)
  t658 = extract<15:8>(v6647)
  t659 = (extract<31:0>(v6987) & 0x1)
  t660 = extract<63:56>(v6990)
  t661 = extract<55:48>(v6990)
  t662 = extract<47:40>(v6990)
  t663 = extract<39:32>(v6990)
  t664 = extract<31:24>(v6989)
  t665 = extract<23:16>(v6989)
  t666 = extract<15:8>(v6989)
  t667 = extract<63:56>(v8129)
  t668 = extract<55:48>(v8129)
  t669 = extract<47:40>(v8129)
  t670 = extract<39:32>(v8129)
  t671 = extract<31:24>(v8129)
  t672 = extract<23:16>(v8129)
  t673 = extract<15:8>(v8129)
  t674 = (extract<31:0>(v4207) * 0xa598f417)
  t675 = (v8405 & 0x7fff)
  t676 = (v8405 - 0x1)
  t677 = (v8446 & 0x7fff)
  t678 = (v8405 >> 0xf)
  t679 = -(extract<15:0>(v8436))
  t680 = extract<31:0>((v8487 + v8465))
  t681 = (v8489 & 0x7fff)
  t682 = (extract<15:0>(v8436) - extract<15:0>(v8454))
  t683 = extract<31:0>((v8517 + v8434))
  t684 = (v8519 + v8489)
  t685 = (v8522 << 0xf)
  t686 = (v8533 | v8454)
  t687 = (v8522 & 0x7fff)
  t688 = (v8405 >> 0x1e)
  t689 = (extract<15:0>(v8494) - extract<15:0>(v8549))
  t690 = extract<31:0>((v8560 + v8610))
  t691 = (((extract<7:0>((v8560 + v8610)) + ((((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0) & ((v8572 == 1) ? 0x1 : 0x0))) + ((((~(v8511) & ~(v8515)) == 1) ? 0x1 : 0x0) | (((~(v8585) & ~(v8589)) == 1) ? 0x1 : 0x0))) + 0x2)
  t692 = zext<?>(v8646)
  t693 = (v8647 << 0x1e)
  t694 = (v8541 & 0x3fffffff)
  t695 = (v8660 | v8650)
  t696 = extract<31:0>((v8821 + v8406))
  t697 = (v8828 + 0x2f6d0af1)
  t698 = (v8831 & 0x7fff)
  t699 = (0x7fff - extract<15:0>(v8857))
  t700 = (v8464 + extract<31:0>(v8898))
  t701 = (0x1ffff + v8911)
  t702 = (0x7fff & v8920)
  t703 = (v8920 << 0xf)
  t704 = (v8937 | v8857)
  t705 = (0x7fff - extract<15:0>(v8929))
  t706 = (v8911 & 0x7fff)
  t707 = (v8945 & 0x3fffffff)
  t708 = ((((((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0) & ((v8983 == 1) ? 0x1 : 0x0)) | (((~(v8970) & ~(v8974)) == 1) ? 0x1 : 0x0)) + (0x3 + extract<7:0>(v8559)))
  t709 = zext<?>(v9019)
  t710 = (v9020 << 0x1e)
  t711 = (v9011 | v9023)
  t712 = extract<63:56>(v9309)
  t713 = extract<55:48>(v9309)
  t714 = extract<47:40>(v9309)
  t715 = extract<39:32>(v9309)
  t716 = extract<31:24>(v9309)
  t717 = extract<23:16>(v9309)
  t718 = extract<15:8>(v9309)
  t719 = extract<63:56>(v10110)
  t720 = extract<55:48>(v10110)
  t721 = extract<47:40>(v10110)
  t722 = extract<39:32>(v10110)
  t723 = extract<31:24>(v10110)
  t724 = extract<23:16>(v10110)
  t725 = extract<15:8>(v10110)
  t726 = extract<63:56>(v10201)
  t727 = extract<55:48>(v10201)
  t728 = extract<47:40>(v10201)
  t729 = extract<39:32>(v10201)
  t730 = extract<31:24>(v10201)
  t731 = extract<23:16>(v10201)
  t732 = extract<15:8>(v10201)
  t733 = extract<63:56>(v10260)
  t734 = extract<55:48>(v10260)
  t735 = extract<47:40>(v10260)
  t736 = extract<39:32>(v10260)
  t737 = extract<31:24>(v10260)
  t738 = extract<23:16>(v10260)
  t739 = extract<15:8>(v10260)
  t740 = extract<63:56>(v10367)
  t741 = extract<55:48>(v10367)
  t742 = extract<47:40>(v10367)
  t743 = extract<39:32>(v10367)
  t744 = extract<31:24>(v10367)
  t745 = extract<23:16>(v10367)
  t746 = extract<15:8>(v10367)
  t747 = extract<63:56>(v10731)
  t748 = extract<55:48>(v10731)
  t749 = extract<47:40>(v10731)
  t750 = extract<39:32>(v10731)
  t751 = extract<31:24>(v10731)
  t752 = extract<23:16>(v10731)
  t753 = extract<15:8>(v10731)
  t754 = extract<63:56>(v10766)
  t755 = extract<55:48>(v10766)
  t756 = extract<47:40>(v10766)
  t757 = extract<39:32>(v10766)
  t758 = extract<31:24>(v10766)
  t759 = extract<23:16>(v10766)
  t760 = extract<15:8>(v10766)
  t761 = extract<63:56>(v11316)
  t762 = extract<55:48>(v11316)
  t763 = extract<47:40>(v11316)
  t764 = extract<39:32>(v11316)
  t765 = extract<31:24>(v11316)
  t766 = extract<23:16>(v11316)
  t767 = extract<15:8>(v11316)
  t768 = extract<63:56>(v11329)
  t769 = extract<55:48>(v11329)
  t770 = extract<47:40>(v11329)
  t771 = extract<39:32>(v11329)
  t772 = extract<31:24>(v11329)
  t773 = extract<23:16>(v11329)
  t774 = extract<15:8>(v11329)
  t775 = extract<63:56>(v11368)
  t776 = extract<55:48>(v11368)
  t777 = extract<47:40>(v11368)
  t778 = extract<39:32>(v11368)
  t779 = extract<31:24>(v11368)
  t780 = extract<23:16>(v11368)
  t781 = extract<15:8>(v11368)
  t782 = extract<63:56>(v11381)
  t783 = extract<55:48>(v11381)
  t784 = extract<47:40>(v11381)
  t785 = extract<39:32>(v11381)
  t786 = extract<31:24>(v11381)
  t787 = extract<23:16>(v11381)
  t788 = extract<15:8>(v11381)
  t789 = extract<63:56>(v11394)
  t790 = extract<55:48>(v11394)
  t791 = extract<47:40>(v11394)
  t792 = extract<39:32>(v11394)
  t793 = extract<31:24>(v11394)
  t794 = extract<23:16>(v11394)
  t795 = extract<15:8>(v11394)
  t796 = extract<63:56>(v11407)
  t797 = extract<55:48>(v11407)
  t798 = extract<47:40>(v11407)
  t799 = extract<39:32>(v11407)
  t800 = extract<31:24>(v11407)
  t801 = extract<23:16>(v11407)
  t802 = extract<15:8>(v11407)
  t803 = extract<63:56>(v10569)
  t804 = extract<55:48>(v10569)
  t805 = extract<47:40>(v10569)
  t806 = extract<39:32>(v10569)
  t807 = extract<31:24>(v10569)
  t808 = extract<23:16>(v10569)
  t809 = extract<15:8>(v10569)
  t810 = extract<63:56>(v11457)
  t811 = extract<55:48>(v11457)
  t812 = extract<47:40>(v11457)
  t813 = extract<39:32>(v11457)
  t814 = extract<31:24>(v11457)
  t815 = extract<23:16>(v11457)
  t816 = extract<15:8>(v11457)
  t817 = extract<63:56>(v11470)
  t818 = extract<55:48>(v11470)
  t819 = extract<47:40>(v11470)
  t820 = extract<39:32>(v11470)
  t821 = extract<31:24>(v11470)
  t822 = extract<23:16>(v11470)
  t823 = extract<15:8>(v11470)
  t824 = extract<63:56>(v11884)
  t825 = extract<55:48>(v11884)
  t826 = extract<47:40>(v11884)
  t827 = extract<39:32>(v11884)
  t828 = extract<31:24>(v11884)
  t829 = extract<23:16>(v11884)
  t830 = extract<15:8>(v11884)
  t831 = extract<63:56>(v12438)
  t832 = extract<55:48>(v12438)
  t833 = extract<47:40>(v12438)
  t834 = extract<39:32>(v12438)
  t835 = extract<31:24>(v12438)
  t836 = extract<23:16>(v12438)
  t837 = extract<15:8>(v12438)
  t838 = extract<31:0>(v11884)
  t839 = extract<63:56>(v12468)
  t840 = extract<55:48>(v12468)
  t841 = extract<47:40>(v12468)
  t842 = extract<39:32>(v12468)
  t843 = extract<63:56>(v12669)
  t844 = extract<55:48>(v12669)
  t845 = extract<47:40>(v12669)
  t846 = extract<39:32>(v12669)
  t847 = extract<31:24>(v12669)
  t848 = extract<23:16>(v12669)
  t849 = extract<15:8>(v12669)
  t850 = extract<63:56>(v12688)
  t851 = extract<55:48>(v12688)
  t852 = extract<47:40>(v12688)
  t853 = extract<39:32>(v12688)
  t854 = extract<31:24>(v12688)
  t855 = extract<23:16>(v12688)
  t856 = extract<15:8>(v12688)
  t857 = extract<63:56>(v12742)
  t858 = extract<55:48>(v12742)
  t859 = extract<47:40>(v12742)
  t860 = extract<39:32>(v12742)
  t861 = extract<31:24>(v12742)
  t862 = extract<23:16>(v12742)
  t863 = extract<15:8>(v12742)
  t864 = extract<63:56>(v12755)
  t865 = extract<55:48>(v12755)
  t866 = extract<47:40>(v12755)
  t867 = extract<39:32>(v12755)
  t868 = extract<31:24>(v12755)
  t869 = extract<23:16>(v12755)
  t870 = extract<15:8>(v12755)
  t871 = extract<63:56>(v12781)
  t872 = extract<55:48>(v12781)
  t873 = extract<47:40>(v12781)
  t874 = extract<39:32>(v12781)
  t875 = extract<31:24>(v12781)
  t876 = extract<23:16>(v12781)
  t877 = extract<15:8>(v12781)
  t878 = extract<63:56>(v12794)
  t879 = extract<55:48>(v12794)
  t880 = extract<47:40>(v12794)
  t881 = extract<39:32>(v12794)
  t882 = extract<31:24>(v12794)
  t883 = extract<23:16>(v12794)
  t884 = extract<15:8>(v12794)
  t885 = extract<63:56>(v12822)
  t886 = extract<55:48>(v12822)
  t887 = extract<47:40>(v12822)
  t888 = extract<39:32>(v12822)
  t889 = extract<31:24>(v12822)
  t890 = extract<23:16>(v12822)
  t891 = extract<15:8>(v12822)
  t892 = extract<63:56>(v13465)
  t893 = extract<55:48>(v13465)
  t894 = extract<47:40>(v13465)
  t895 = extract<39:32>(v13465)
  t896 = extract<31:24>(v13465)
  t897 = extract<23:16>(v13465)
  t898 = extract<15:8>(v13465)
  t899 = extract<63:56>(v13736)
  t900 = extract<55:48>(v13736)
  t901 = extract<47:40>(v13736)
  t902 = extract<39:32>(v13736)
  t903 = extract<31:24>(v13736)
  t904 = extract<23:16>(v13736)
  t905 = extract<15:8>(v13736)
  t906 = extract<63:56>(v12701)
  t907 = extract<55:48>(v12701)
  t908 = extract<47:40>(v12701)
  t909 = extract<39:32>(v12701)
  t910 = extract<31:24>(v12701)
  t911 = extract<23:16>(v12701)
  t912 = extract<15:8>(v12701)
  t913 = (v13963 - v13970)
  t914 = (extract<31:0>(v14002) & extract<31:0>(v13912))
  t915 = extract<63:56>(v14005)
  t916 = extract<55:48>(v14005)
  t917 = extract<47:40>(v14005)
  t918 = extract<39:32>(v14005)
  t919 = extract<31:24>(v14004)
  t920 = extract<23:16>(v14004)
  t921 = extract<15:8>(v14004)
  t922 = extract<63:56>(v14072)
  t923 = extract<55:48>(v14072)
  t924 = extract<47:40>(v14072)
  t925 = extract<39:32>(v14072)
  t926 = extract<31:24>(v14072)
  t927 = extract<23:16>(v14072)
  t928 = extract<15:8>(v14072)
  t929 = extract<63:56>(v18047)
  t930 = extract<55:48>(v18047)
  t931 = extract<47:40>(v18047)
  t932 = extract<39:32>(v18047)
  t933 = extract<31:24>(v18047)
  t934 = extract<23:16>(v18047)
  t935 = extract<15:8>(v18047)
  t936 = extract<63:56>(v18137)
  t937 = extract<55:48>(v18137)
  t938 = extract<47:40>(v18137)
  t939 = extract<39:32>(v18137)
  t940 = extract<31:24>(v18137)
  t941 = extract<23:16>(v18137)
  t942 = extract<15:8>(v18137)
  t943 = ((v18231 == 1) ? 0x1 : 0x0)
  t944 = extract<31:0>(v18233)
  t945 = extract<63:56>(v18302)
  t946 = extract<55:48>(v18302)
  t947 = extract<47:40>(v18302)
  t948 = extract<39:32>(v18302)
  t949 = extract<31:24>(v18302)
  t950 = extract<23:16>(v18302)
  t951 = extract<15:8>(v18302)
  t952 = extract<63:56>(v19717)
  t953 = extract<55:48>(v19717)
  t954 = extract<47:40>(v19717)
  t955 = extract<39:32>(v19717)
  t956 = extract<31:24>(v19717)
  t957 = extract<23:16>(v19717)
  t958 = extract<15:8>(v19717)
  t959 = extract<31:0>(v19653)
  t960 = (v19771 & 0x1)
  t961 = extract<63:56>(v20293)
  t962 = extract<55:48>(v20293)
  t963 = extract<47:40>(v20293)
  t964 = extract<39:32>(v20293)
  t965 = extract<31:24>(v20293)
  t966 = extract<23:16>(v20293)
  t967 = extract<15:8>(v20293)
  t968 = extract<63:56>(v19786)
  t969 = extract<55:48>(v19786)
  t970 = extract<47:40>(v19786)
  t971 = extract<39:32>(v19786)
  t972 = extract<31:24>(v19774)
  t973 = extract<23:16>(v19774)
  t974 = extract<15:8>(v19774)
  t975 = extract<63:56>(v20408)
  t976 = extract<55:48>(v20408)
  t977 = extract<47:40>(v20408)
  t978 = extract<39:32>(v20408)
  t979 = extract<31:24>(v20408)
  t980 = extract<23:16>(v20408)
  t981 = extract<15:8>(v20408)
  t982 = extract<63:56>(v20484)
  t983 = extract<55:48>(v20484)
  t984 = extract<47:40>(v20484)
  t985 = extract<39:32>(v20484)
  t986 = extract<31:24>(v20484)
  t987 = extract<23:16>(v20484)
  t988 = extract<15:8>(v20484)
  t989 = (extract<31:0>(v21827) | 0xfdb0eb61)
  t990 = (v21829 & 0x1)
  t991 = extract<63:56>(v21838)
  t992 = extract<55:48>(v21838)
  t993 = extract<47:40>(v21838)
  t994 = extract<39:32>(v21838)
  t995 = extract<31:24>(v21837)
  t996 = extract<23:16>(v21837)
  t997 = extract<15:8>(v21837)
  t998 = (v21887 & extract<31:0>(v21885))
  t999 = (0x1 | v21890)
  t1000 = (0x1 | v21909)
  t1001 = (0x1 | v21926)
  t1002 = (0x1 | v21936)
  t1003 = (0x1 | v21946)
  t1004 = (0x1 | v21963)
  t1005 = (v21982 & 0x9e)
  t1006 = (v21992 & 0x1)
  t1007 = (v22000 | v21837)
  t1008 = extract<63:56>(v22009)
  t1009 = extract<55:48>(v22009)
  t1010 = extract<47:40>(v22009)
  t1011 = extract<39:32>(v22009)
  t1012 = extract<31:24>(v22008)
  t1013 = extract<23:16>(v22008)
  t1014 = extract<15:8>(v22008)
  t1015 = extract<63:56>(v22153)
  t1016 = extract<55:48>(v22153)
  t1017 = extract<47:40>(v22153)
  t1018 = extract<39:32>(v22153)
  t1019 = extract<31:24>(v22153)
  t1020 = extract<23:16>(v22153)
  t1021 = extract<15:8>(v22153)
  t1022 = extract<63:56>(v22172)
  t1023 = extract<55:48>(v22172)
  t1024 = extract<47:40>(v22172)
  t1025 = extract<39:32>(v22172)
  t1026 = extract<31:24>(v22172)
  t1027 = extract<23:16>(v22172)
  t1028 = extract<15:8>(v22172)
  t1029 = extract<63:56>(v22207)
  t1030 = extract<55:48>(v22207)
  t1031 = extract<47:40>(v22207)
  t1032 = extract<39:32>(v22207)
  t1033 = extract<31:24>(v22207)
  t1034 = extract<23:16>(v22207)
  t1035 = extract<15:8>(v22207)
  t1036 = extract<63:56>(v22281)
  t1037 = extract<55:48>(v22281)
  t1038 = extract<47:40>(v22281)
  t1039 = extract<39:32>(v22281)
  t1040 = extract<31:24>(v22281)
  t1041 = extract<23:16>(v22281)
  t1042 = extract<15:8>(v22281)
  t1043 = extract<63:56>(v22305)
  t1044 = extract<55:48>(v22305)
  t1045 = extract<47:40>(v22305)
  t1046 = extract<39:32>(v22305)
  t1047 = extract<31:24>(v22305)
  t1048 = extract<23:16>(v22305)
  t1049 = extract<15:8>(v22305)
  t1050 = extract<63:56>(v22374)
  t1051 = extract<55:48>(v22374)
  t1052 = extract<47:40>(v22374)
  t1053 = extract<39:32>(v22374)
  t1054 = extract<31:24>(v22374)
  t1055 = extract<23:16>(v22374)
  t1056 = extract<15:8>(v22374)
  t1057 = extract<63:56>(v22734)
  t1058 = extract<55:48>(v22734)
  t1059 = extract<47:40>(v22734)
  t1060 = extract<39:32>(v22734)
  t1061 = extract<31:24>(v22734)
  t1062 = extract<23:16>(v22734)
  t1063 = extract<15:8>(v22734)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411111f6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14099263f: mov rbp, rsp
    rbp = v2770;

    // 0x140992649: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140992651: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140992688: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1409926ae: mov rsi, rcx
    rsi = v2869;

    // 0x1409926b1: mov rbx, rcx
    rbx = v2869;

    // 0x1409926c1: mov r8, r15
    r8 = v2856;

    // 0x1409926c4: xor r8, rdi
    r8 = v2900;

    // 0x1409926cb: mov rcx, r8
    rcx = v2911;

    // 0x1409926d2: mov r9, r8
    r9 = v2911;

    // 0x1409926fa: mov r8, r15
    r8 = v2856;

    // 0x1409926fd: xor r8, rdi
    r8 = v2961;

    // 0x140992704: mov rcx, r8
    rcx = v2972;

    // 0x14099270b: mov rsi, r8
    rsi = v2972;

    // 0x14099271f: mov r11, r9
    r11 = v2957;

    // 0x14099272c: mov r8, r15
    r8 = v2856;

    // 0x14099272f: xor r8, rdi
    r8 = v3021;

    // 0x140992736: mov rcx, r8
    rcx = v3032;

    // 0x14099273d: mov r9, r8
    r9 = v3032;

    // 0x140992779: mov rdi, r10
    rdi = v2792;

    // 0x14099277f: mov r10, rdi
    r10 = v3112;

    // 0x140992784: or rsi, rcx
    rsi = v3063;

    // 0x14099279e: mov rdi, r15
    rdi = v2856;

    // 0x1409927a1: xor rdi, rsi
    rdi = v3147;

    // 0x1409927a8: mov rcx, rdi
    rcx = v3158;

    // 0x1409927af: mov r8, rdi
    r8 = v3158;

    // 0x1409927f1: imul rdx, rax
    rdx = v2942;

    // 0x1409927f5: mov rsi, rax
    rsi = v3251;

    // 0x140992808: mov rcx, rbx
    rcx = v2890;

    // 0x14099281e: mov rdi, r10
    rdi = v3120;

    // 0x14099282e: imul rdx, rsi
    rdx = v3293;

    // 0x140992842: mov rdx, rbx
    rdx = v2890;

    // 0x140992845: mov rcx, rbx
    rcx = v2890;

    // 0x14099286c: imul rbx, rsi
    rbx = v3356;

    // 0x140992883: mov rcx, rdx
    rcx = v3342;

    // 0x140992886: mov r8, rdx
    r8 = v3342;

    // 0x1409928b5: imul rdx, rsi
    rdx = v3439;

    // 0x1409928bc: mov r9, rcx
    r9 = v3491;

    // 0x1409928cc: mov rcx, r8
    rcx = v3416;

    // 0x1409928e2: mov r11, r12
    r11 = v2673;

    // 0x1409928f9: imul rdx, rsi
    rdx = v3522;

    // 0x140992900: mov rax, qword ptr [rbp - 0x20]
    rax = v2843;

    // 0x140992904: imul r14, rax
    r14 = v3264;

    // 0x140992908: imul r10, rax
    r10 = v3325;

    // 0x14099290c: imul rbx, rax
    rbx = v3397;

    // 0x140992910: imul r9, rax
    r9 = v3499;

    // 0x14099292a: imul r12, rax
    r12 = v3565;

    // 0x14099293e: mov rsi, r15
    rsi = v2856;

    // 0x14099295d: or rcx, rax
    rcx = v3643;

    // 0x140992962: mov rax, r15
    rax = v2856;

    // 0x140992986: or rcx, rax
    rcx = v3765;

    // 0x1409929be: imul r8, rdx
    r8 = v3836;

    // 0x140992a01: mov rsi, qword ptr [r11 + 0x100]
    rsi = v2055;

    // 0x140992a0f: sub rsi, rax
    rsi = t1;

    // 0x140992a12: add rsi, rcx
    rsi = t2;

    // 0x140992a1f: add r11, rsi
    r11 = t3;

    // 0x140992a37: mov rax, rdi
    rax = v3955;

    // 0x140992a3a: xor rax, r9
    rax = v3968;

    // 0x140992a41: mov rcx, rax
    rcx = v3979;

    // 0x140992a48: mov r13, rax
    r13 = v3979;

    // 0x140992a5f: mov rax, rdi
    rax = v3955;

    // 0x140992a62: xor rax, rsi
    rax = v4015;

    // 0x140992a69: mov rcx, rax
    rcx = v4026;

    // 0x140992a70: mov rdx, rax
    rdx = v4026;

    // 0x140992aae: mov rsi, rdi
    rsi = v3955;

    // 0x140992ab1: xor rsi, rax
    rsi = v4093;

    // 0x140992ab8: mov rcx, rsi
    rcx = v4115;

    // 0x140992abf: mov r9, rsi
    r9 = v4115;

    // 0x140992ae9: mov rax, qword ptr [rbp - 0x118]
    rax = v2673;

    // 0x140992af7: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x140992b01: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x140992b22: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x140992b38: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x140992b43: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x140992b51: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x140992b5f: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x140992b89: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x140992b97: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x140992bc1: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x140992bfc: mov r14, rax
    r14 = v4441;

    // 0x140992c03: mov r10, rsi
    r10 = v4483;

    // 0x140992c17: mov rsi, rdi
    rsi = v3955;

    // 0x140992c1a: xor rsi, rax
    rsi = v4498;

    // 0x140992c21: mov rcx, rsi
    rcx = v4509;

    // 0x140992c28: mov r9, rsi
    r9 = v4509;

    // 0x140992c37: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3587;

    // 0x140992c7a: imul r11, rax
    r11 = v3947;

    // 0x140992c85: mov rax, r14
    rax = v4651;

    // 0x140992c8b: add rax, r11
    rax = t4;

    // 0x140992c98: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2794;

    // 0x140992c9f: mov r11, qword ptr [rbp - 0x60]
    r11 = v3342;

    // 0x140992ca3: mov rsi, r11
    rsi = v4682;

    // 0x140992cb6: mov r10, qword ptr [rbp - 0x98]
    r10 = v2792;

    // 0x140992cbd: mov rsi, r10
    rsi = v4704;

    // 0x140992cc6: mov r13, qword ptr [rbp - 0x50]
    r13 = v3262;

    // 0x140992cca: imul rdi, r13
    rdi = v4696;

    // 0x140992cd1: mov r15, qword ptr [rbp - 0x38]
    r15 = v3903;

    // 0x140992cd5: imul rax, r15
    rax = v4663;

    // 0x140992cd9: add r8, rax
    r8 = t5;

    // 0x140992cdc: sub rsi, rax
    rsi = t6;

    // 0x140992ce9: add rax, rsi
    rax = t7;

    // 0x140992cec: imul rax, qword ptr [rbp - 0x20]
    rax = v4762;

    // 0x140992cf1: mov rdx, qword ptr [rax + r8]
    rdx = v2856;

    // 0x140992d06: mov rcx, rdx
    rcx = v4774;

    // 0x140992d09: mov rdi, rdx
    rdi = v4774;

    // 0x140992d20: or rsi, rcx
    rsi = v4789;

    // 0x140992d26: mov rcx, rdi
    rcx = v4798;

    // 0x140992d43: or rsi, rcx
    rsi = v4889;

    // 0x140992d46: mov r8, rsi
    r8 = v4896;

    // 0x140992d57: mov rsi, rdi
    rsi = v4798;

    // 0x140992d5a: mov r9, rdi
    r9 = v4798;

    // 0x140992d5d: xor rsi, rdx
    rsi = v4916;

    // 0x140992d64: mov rcx, rsi
    rcx = v4929;

    // 0x140992d6b: mov rax, rsi
    rax = v4929;

    // 0x140992d82: xor rdi, rsi
    rdi = v4965;

    // 0x140992d89: mov rcx, rdi
    rcx = v4974;

    // 0x140992d90: mov r12, rdi
    r12 = v4974;

    // 0x140992db2: mov rsi, r9
    rsi = v4920;

    // 0x140992db9: xor rsi, rdx
    rsi = v5025;

    // 0x140992dc0: mov rcx, rsi
    rcx = v5047;

    // 0x140992dc7: mov rdi, rsi
    rdi = v5047;

    // 0x140992dfc: mov rax, r14
    rax = v4651;

    // 0x140992e04: or rsi, rcx
    rsi = v5078;

    // 0x140992e14: mov rdi, r9
    rdi = v4920;

    // 0x140992e17: xor rdi, rsi
    rdi = v5149;

    // 0x140992e1e: mov rcx, rdi
    rcx = v5160;

    // 0x140992e25: mov r8, rdi
    r8 = v5160;

    // 0x140992e54: imul rcx, rax
    rcx = v5125;

    // 0x140992e66: mov r8, rbx
    r8 = v4673;

    // 0x140992e6c: mov r9, r11
    r9 = v4682;

    // 0x140992e6f: mov rcx, r11
    rcx = v4682;

    // 0x140992e82: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3309;

    // 0x140992e96: mov rsi, r13
    rsi = v4724;

    // 0x140992e99: imul rdx, r13
    rdx = v5279;

    // 0x140992ea0: mov r13, rcx
    r13 = v5313;

    // 0x140992eb0: mov rcx, r11
    rcx = v4682;

    // 0x140992ed3: imul rdx, rsi
    rdx = v5344;

    // 0x140992ed7: mov rdi, rsi
    rdi = v5307;

    // 0x140992efa: mov rcx, r10
    rcx = v4704;

    // 0x140992efd: mov rsi, r14
    rsi = v4651;

    // 0x140992f20: mov r10, qword ptr [rbp - 0x28]
    r10 = v3821;

    // 0x140992f24: imul rax, r10
    rax = v5403;

    // 0x140992f2f: mov rdx, rsi
    rdx = v5413;

    // 0x140992f38: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5442;

    // 0x140992f60: imul rsi, rdi
    rsi = v5507;

    // 0x140992f6d: imul rcx, r15
    rcx = v5480;

    // 0x140992f8b: mov rsi, rax
    rsi = v5584;

    // 0x140992f8e: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2856;

    // 0x140992f95: mov r11, r15
    r11 = v5594;

    // 0x140992fa6: mov rax, r11
    rax = v5598;

    // 0x140992fac: mov rcx, rax
    rcx = v5609;

    // 0x140992fbd: imul r14, r10
    r14 = v5636;

    // 0x140992fc8: mov r9, qword ptr [rbp - 0x20]
    r9 = v2843;

    // 0x140992fcc: imul r13, r9
    r13 = v5321;

    // 0x140992fd7: imul r12, r9
    r12 = v5376;

    // 0x140992fe5: mov r11, r8
    r11 = v5256;

    // 0x140992ffa: imul rsi, r9
    rsi = v5592;

    // 0x14099301f: mov rsi, rdx
    rsi = v5744;

    // 0x140993022: add rax, rcx
    rax = v5614;

    // 0x14099304c: mov r10, rax
    r10 = v5750;

    // 0x140993053: mov rcx, rax
    rcx = v5750;

    // 0x140993095: mov r15, rax
    r15 = v5750;

    // 0x140993130: mov rax, qword ptr [rbp - 0x158]
    rax = v4298;

    // 0x140993154: imul rcx, qword ptr [rbp - 0x38]
    rcx = v6184;

    // 0x140993177: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4920;

    // 0x14099317b: xor rsi, rdx
    rsi = v6233;

    // 0x140993182: mov rcx, rsi
    rcx = v6244;

    // 0x140993189: mov rdi, rsi
    rdi = v6244;

    // 0x140993193: imul r8, r9
    r8 = v6223;

    // 0x1409931c6: mov r8, qword ptr [rbp - 0x148]
    r8 = v4402;

    // 0x1409931cd: mov rax, r8
    rax = v6326;

    // 0x1409931d0: xor rax, rsi
    rax = t8;

    // 0x1409931d3: imul rax, rsi
    rax = t9;

    // 0x1409931d7: mov rcx, rax
    rcx = v6337;

    // 0x1409931da: shr rcx, 0x3c
    rcx = t10;

    // 0x1409931de: mov rdx, rax
    rdx = v6337;

    // 0x1409931e1: shr rdx, 0x20
    rdx = t11;

    // 0x1409931e5: shr rdx, cl
    rdx = t12;

    // 0x1409931e8: xor rdx, rax
    rdx = t13;

    // 0x1409931f5: mov rdi, r8
    rdi = v6326;

    // 0x1409931f8: xor rdi, r12
    rdi = t14;

    // 0x1409931fb: imul rdi, r12
    rdi = t15;

    // 0x1409931ff: mov rcx, rdi
    rcx = v6384;

    // 0x140993202: shr rcx, 0x3c
    rcx = t16;

    // 0x140993206: mov rax, rdi
    rax = v6384;

    // 0x140993209: shr rax, 0x20
    rax = t17;

    // 0x14099320d: shr rax, cl
    rax = t18;

    // 0x140993210: imul rdx, rsi
    rdx = t19;

    // 0x140993214: xor rax, rdi
    rax = t20;

    // 0x140993217: imul rax, r12
    rax = t21;

    // 0x14099321b: xor rdx, rax
    rdx = t22;

    // 0x140993228: mov rdi, r8
    rdi = v6326;

    // 0x14099322b: mov rbx, r8
    rbx = v6326;

    // 0x14099322e: xor rdi, rsi
    rdi = t23;

    // 0x140993231: imul rdi, rsi
    rdi = t24;

    // 0x140993235: mov rcx, rdi
    rcx = v6448;

    // 0x140993238: shr rcx, 0x3c
    rcx = t25;

    // 0x14099323c: mov r8, rdi
    r8 = v6448;

    // 0x14099323f: shr r8, 0x20
    r8 = t26;

    // 0x140993243: shr r8, cl
    r8 = t27;

    // 0x140993250: xor rcx, rdx
    rcx = t28;

    // 0x140993253: xor r8, rdi
    r8 = t29;

    // 0x140993256: imul r8, rsi
    r8 = t30;

    // 0x14099325a: xor r8, rax
    r8 = t31;

    // 0x140993267: xor rdx, r8
    rdx = t32;

    // 0x14099326a: or rdx, rcx
    rdx = t33;

    // 0x140993277: mov rdi, rbx
    rdi = v6439;

    // 0x14099327a: xor rdi, rsi
    rdi = t34;

    // 0x14099327d: imul rdi, rsi
    rdi = t35;

    // 0x140993281: mov rcx, rdi
    rcx = v6531;

    // 0x140993284: shr rcx, 0x3c
    rcx = t36;

    // 0x140993288: mov r8, rdi
    r8 = v6531;

    // 0x14099328b: shr r8, 0x20
    r8 = t37;

    // 0x14099328f: shr r8, cl
    r8 = t38;

    // 0x140993292: xor r8, rdi
    r8 = t39;

    // 0x140993295: imul r8, rsi
    r8 = t40;

    // 0x140993299: xor r8, rax
    r8 = t41;

    // 0x1409932a6: xor rax, r8
    rax = t42;

    // 0x1409932ab: or rax, rdx
    rax = t43;

    // 0x1409932ae: setne cl
    rcx = t44;

    // 0x1409932b1: mov rdi, rcx
    rdi = v6601;

    // 0x1409932be: mov r8, qword ptr [rbp - 0x88]
    r8 = v4272;

    // 0x1409932c5: mov rdx, r8
    rdx = v6607;

    // 0x1409932c8: xor rdx, rax
    rdx = t45;

    // 0x1409932cb: imul rdx, rax
    rdx = t46;

    // 0x1409932cf: mov rcx, rdx
    rcx = v6618;

    // 0x1409932d2: shr rcx, 0x3c
    rcx = t47;

    // 0x1409932d6: mov rsi, rdx
    rsi = v6618;

    // 0x1409932d9: shr rsi, 0x20
    rsi = t48;

    // 0x1409932dd: shr rsi, cl
    rsi = t49;

    // 0x1409932e0: and edi, dword ptr [rbp - 0x48]
    rdi = t50;

    // 0x1409932e3: mov rbx, rdi
    rbx = v6648;

    // 0x1409932ea: xor rsi, rdx
    rsi = t51;

    // 0x1409932ed: imul rsi, rax
    rsi = t52;

    // 0x1409932fb: mov rdi, r8
    rdi = v6607;

    // 0x1409932fe: mov r9, r8
    r9 = v6607;

    // 0x140993301: xor rdi, rax
    rdi = t53;

    // 0x140993304: imul rdi, rax
    rdi = t54;

    // 0x140993308: mov rcx, rdi
    rcx = v6692;

    // 0x14099330b: shr rcx, 0x3c
    rcx = t55;

    // 0x14099330f: mov rdx, rdi
    rdx = v6692;

    // 0x140993312: shr rdx, 0x20
    rdx = t56;

    // 0x140993316: shr rdx, cl
    rdx = t57;

    // 0x140993319: xor rdx, rdi
    rdx = t58;

    // 0x14099331c: imul rdx, rax
    rdx = t59;

    // 0x140993320: xor rsi, rdx
    rsi = t60;

    // 0x14099332d: xor rax, rsi
    rax = t61;

    // 0x14099333a: xor r8, rdi
    r8 = t62;

    // 0x14099333d: imul r8, rdi
    r8 = t63;

    // 0x140993341: mov rcx, r8
    rcx = v6757;

    // 0x140993344: shr rcx, 0x3c
    rcx = t64;

    // 0x140993348: mov rsi, r8
    rsi = v6757;

    // 0x14099334b: shr rsi, 0x20
    rsi = t65;

    // 0x14099334f: shr rsi, cl
    rsi = t66;

    // 0x140993352: xor rsi, r8
    rsi = t67;

    // 0x140993355: imul rsi, rdi
    rsi = t68;

    // 0x140993359: xor rsi, rdx
    rsi = t69;

    // 0x140993366: mov r8, r9
    r8 = v6683;

    // 0x140993369: mov r14, r9
    r14 = v6683;

    // 0x14099336c: xor r8, rdi
    r8 = t70;

    // 0x14099336f: imul r8, rdi
    r8 = t71;

    // 0x140993373: mov rcx, r8
    rcx = v6817;

    // 0x140993376: shr rcx, 0x3c
    rcx = t72;

    // 0x14099337a: mov r9, r8
    r9 = v6817;

    // 0x14099337d: shr r9, 0x20
    r9 = t73;

    // 0x140993381: shr r9, cl
    r9 = t74;

    // 0x14099338e: xor rcx, rsi
    rcx = t75;

    // 0x140993391: or rcx, rax
    rcx = t76;

    // 0x140993394: xor r9, r8
    r9 = t77;

    // 0x140993397: imul r9, rdi
    r9 = t78;

    // 0x14099339b: xor r9, rdx
    r9 = t79;

    // 0x1409933a8: xor rsi, r9
    rsi = t80;

    // 0x1409933b9: mov r8, qword ptr [rbp - 0x28]
    r8 = v3821;

    // 0x1409933ce: sub rax, r10
    rax = v6932;

    // 0x1409933de: imul rax, rdi
    rax = v6953;

    // 0x1409933e2: mov r9, rax
    r9 = v6961;

    // 0x1409933ec: or rsi, rcx
    rsi = t81;

    // 0x1409933f4: sete cl
    rcx = t82;

    // 0x1409933f7: and ecx, r8d
    rcx = t83;

    // 0x1409933fa: mov rax, rcx
    rax = v6990;

    // 0x14099340b: mov r8, r14
    r8 = v6808;

    // 0x14099340e: xor r8, rdi
    r8 = t84;

    // 0x140993411: imul r8, rdi
    r8 = t85;

    // 0x140993415: mov rcx, r8
    rcx = v7021;

    // 0x140993418: shr rcx, 0x3c
    rcx = t86;

    // 0x14099341c: mov rsi, r8
    rsi = v7021;

    // 0x14099341f: shr rsi, 0x20
    rsi = t87;

    // 0x140993423: shr rsi, cl
    rsi = t88;

    // 0x140993426: xor rsi, r8
    rsi = t89;

    // 0x140993429: imul rsi, rdi
    rsi = t90;

    // 0x14099342d: xor rsi, rdx
    rsi = t91;

    // 0x140993430: lea r15, [r10 + r9]
    r15 = v6965;

    // 0x140993434: sub rsi, r15
    rsi = t92;

    // 0x140993437: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4920;

    // 0x14099343b: mov r8, rdx
    r8 = v7078;

    // 0x14099343e: xor r8, r12
    r8 = v6373;

    // 0x140993445: mov rcx, r8
    rcx = v7089;

    // 0x14099344c: mov rdi, r8
    rdi = v7089;

    // 0x140993460: add r14, rsi
    r14 = t93;

    // 0x140993474: mov r9, rdx
    r9 = v7078;

    // 0x140993477: xor r9, r8
    r9 = v7139;

    // 0x14099347e: mov rcx, r9
    rcx = v7150;

    // 0x140993485: mov rsi, r9
    rsi = v7150;

    // 0x140993496: imul r14, rax
    r14 = t94;

    // 0x1409934b8: mov r9, rdx
    r9 = v7078;

    // 0x1409934bb: xor r9, rdi
    r9 = v7214;

    // 0x1409934c2: mov rcx, r9
    rcx = v7225;

    // 0x1409934c9: mov r10, r9
    r10 = v7225;

    // 0x140993500: mov r9, rdx
    r9 = v7078;

    // 0x140993503: xor r9, r8
    r9 = v7308;

    // 0x14099350a: mov rcx, r9
    rcx = v7319;

    // 0x140993511: mov r10, r9
    r10 = v7319;

    // 0x14099354e: mov rax, qword ptr [rbp - 0xe0]
    rax = v3955;

    // 0x140993555: xor rax, rsi
    rax = v7407;

    // 0x14099355c: mov rcx, rax
    rcx = v7418;

    // 0x140993563: mov rdi, rax
    rdi = v7418;

    // 0x14099357b: mov rax, qword ptr [rbp - 0x38]
    rax = v3903;

    // 0x140993586: add r15, r14
    r15 = t95;

    // 0x140993593: sub r10, r15
    r10 = t96;

    // 0x140993596: imul r10, r8
    r10 = v7495;

    // 0x14099359a: sub rdi, r15
    rdi = t97;

    // 0x14099359d: sub rdi, r10
    rdi = t98;

    // 0x1409935aa: add r13, rdi
    r13 = t99;

    // 0x1409935b7: mov rdi, rdx
    rdi = v7078;

    // 0x1409935ba: xor rdi, rsi
    rdi = v7533;

    // 0x1409935c1: mov rcx, rdi
    rcx = v7544;

    // 0x1409935c8: mov r12, rdi
    r12 = v7544;

    // 0x1409935dc: mov r9, rdx
    r9 = v7078;

    // 0x1409935df: xor r9, r8
    r9 = v7573;

    // 0x1409935e6: mov rcx, r9
    rcx = v7584;

    // 0x1409935ed: mov rbx, r9
    rbx = v7584;

    // 0x140993605: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4629;

    // 0x14099360f: imul r13, rcx
    r13 = v7525;

    // 0x14099363f: mov r8, rdx
    r8 = v7078;

    // 0x140993642: xor r8, rdi
    r8 = v7702;

    // 0x140993649: mov rcx, r8
    rcx = v7713;

    // 0x140993650: mov r9, r8
    r9 = v7713;

    // 0x14099365a: mov rax, qword ptr [rbp - 0x30]
    rax = v4896;

    // 0x14099365e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5239;

    // 0x140993665: mov rax, qword ptr [rbp - 0xc8]
    rax = v5644;

    // 0x14099369f: xor rdx, rdi
    rdx = v7802;

    // 0x1409936a6: mov rcx, rdx
    rcx = v7811;

    // 0x1409936ad: mov r9, rdx
    r9 = v7811;

    // 0x1409936de: lea r9, [r10 + r13]
    r9 = t100;

    // 0x1409936e2: add r15, r9
    r15 = t101;

    // 0x1409936ef: sub r12, r15
    r12 = t102;

    // 0x1409936fc: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2856;

    // 0x140993703: xor r15, r8
    r15 = v7911;

    // 0x14099370a: mov rcx, r15
    rcx = v7922;

    // 0x140993711: mov rax, r15
    rax = v7922;

    // 0x140993718: shr rax, cl
    rax = v7937;

    // 0x140993729: add r14, qword ptr [rbp - 0xc0]
    r14 = t103;

    // 0x140993730: sub rax, qword ptr [rbp - 0xa0]
    rax = v7962;

    // 0x14099373e: sub rax, r14
    rax = t104;

    // 0x140993741: sub rax, r10
    rax = t105;

    // 0x140993744: sub rax, r13
    rax = t106;

    // 0x14099374e: mov r8, qword ptr [rbp - 0x20]
    r8 = v2843;

    // 0x140993759: imul r12, rcx
    r12 = v7903;

    // 0x14099375d: sub rax, r12
    rax = t107;

    // 0x14099376a: add rcx, rax
    rcx = t108;

    // 0x14099376d: add r14, qword ptr [rbp - 0x120]
    r14 = t109;

    // 0x140993774: add r14, r9
    r14 = t110;

    // 0x140993777: add r14, r12
    r14 = t111;

    // 0x140993784: add rdi, r14
    rdi = t112;

    // 0x140993787: mov rax, qword ptr [rbp - 0x50]
    rax = v3262;

    // 0x140993792: imul rcx, rax
    rcx = v8063;

    // 0x140993796: add rdi, rcx
    rdi = t113;

    // 0x1409937a7: mov r8, rsi
    r8 = v7756;

    // 0x1409937aa: xor r8, rdx
    r8 = v8148;

    // 0x1409937b1: mov rcx, r8
    rcx = v8159;

    // 0x1409937b8: mov rax, r8
    rax = v8159;

    // 0x1409937cc: mov r10, rsi
    r10 = v7756;

    // 0x1409937cf: xor r10, r9
    r10 = v8188;

    // 0x1409937d6: mov rcx, r10
    rcx = v8199;

    // 0x1409937dd: mov r11, r10
    r11 = v8199;

    // 0x14099380f: mov r9, rsi
    r9 = v7756;

    // 0x140993812: xor r9, rdx
    r9 = v8266;

    // 0x140993819: mov rcx, r9
    rcx = v8277;

    // 0x140993820: mov r10, r9
    r10 = v8277;

    // 0x14099384e: xor rsi, r8
    rsi = v8340;

    // 0x140993855: mov rcx, rsi
    rcx = v8349;

    // 0x14099385c: mov r9, rsi
    r9 = v8349;

    // 0x14099387d: imul r10d, dword ptr [rbp - 0x90], 0xa598f417
    r10 = t114;

    // 0x14099389a: lea edx, [rax + r10]
    rdx = t114;

    // 0x1409938a3: and edx, edi
    rdx = t115;

    // 0x1409938a5: lea r11d, [rax + r10]
    r11 = t114;

    // 0x1409938a9: dec r11d
    r11 = t116;

    // 0x1409938ac: and r11d, edi
    r11 = t117;

    // 0x1409938af: mov r9d, r10d
    r9 = t114;

    // 0x1409938b2: shr r9d, 0xf
    r9 = t118;

    // 0x1409938bb: seta cl
    rcx = t119;

    // 0x1409938be: lea r14d, [rcx + r9]
    r14 = t120;

    // 0x1409938c2: mov r15d, r14d
    r15 = t120;

    // 0x1409938c5: and r15d, edi
    r15 = t121;

    // 0x1409938cf: seta r8b
    r8 = t122;

    // 0x1409938d3: lea edx, [r8 + rdi]
    rdx = t123;

    // 0x1409938d7: add edx, r14d
    rdx = t124;

    // 0x1409938da: mov r12d, edx
    r12 = t124;

    // 0x1409938dd: shl edx, 0xf
    rdx = t125;

    // 0x1409938e0: or edx, r11d
    rdx = t126;

    // 0x1409938e3: and r12d, edi
    r12 = t127;

    // 0x1409938e6: mov r14d, r10d
    r14 = t114;

    // 0x1409938e9: shr r14d, 0x1e
    r14 = t128;

    // 0x1409938f0: sete r11b
    r11 = t129;

    // 0x1409938f4: and cl, r11b
    rcx = t130;

    // 0x140993902: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5661;

    // 0x140993909: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4920;

    // 0x140993911: seta r11b
    r11 = t131;

    // 0x140993915: mov rax, qword ptr [rbp - 0x68]
    rax = v2794;

    // 0x140993919: lea r15d, [r14 + rax]
    r15 = t132;

    // 0x14099391d: add r15b, cl
    r15 = t133;

    // 0x140993920: or r8b, r11b
    r8 = t134;

    // 0x140993923: add r15b, r8b
    r15 = t135;

    // 0x140993926: add r15b, 2
    r15 = t136;

    // 0x14099392a: movzx r8d, r15b
    r8 = t137;

    // 0x14099392e: shl r8d, 0x1e
    r8 = t138;

    // 0x140993937: and edx, eax
    rdx = t139;

    // 0x140993943: mov rax, rbx
    rax = v8595;

    // 0x140993946: mov r12, rbx
    r12 = v8595;

    // 0x140993949: xor r12, r11
    r12 = v8668;

    // 0x140993950: mov rcx, r12
    rcx = v8681;

    // 0x140993957: mov rsi, r12
    rsi = v8681;

    // 0x140993961: or edx, r8d
    rdx = t140;

    // 0x14099396b: mov rbx, rsi
    rbx = v8725;

    // 0x14099397f: mov r11, rax
    r11 = v8670;

    // 0x140993982: xor r11, r8
    r11 = v8742;

    // 0x140993989: mov rcx, r11
    rcx = v8753;

    // 0x140993990: mov rax, r11
    rax = v8753;

    // 0x1409939b2: mov rsi, rdx
    rsi = v8711;

    // 0x1409939b5: imul rsi, r12
    rsi = t141;

    // 0x1409939c6: lea r13d, [r8 + r10]
    r13 = t142;

    // 0x1409939ca: add r13d, 0x2f6d0af1
    r13 = t143;

    // 0x1409939dd: and r13d, edi
    r13 = t144;

    // 0x1409939f3: seta r11b
    r11 = t145;

    // 0x1409939fe: mov r15, qword ptr [rbp - 0xf0]
    r15 = v5676;

    // 0x140993a10: add r9d, r11d
    r9 = t146;

    // 0x140993a13: add r10d, r9d
    r10 = t147;

    // 0x140993a16: and edi, r10d
    rdi = t148;

    // 0x140993a19: shl r10d, 0xf
    r10 = t149;

    // 0x140993a1d: or r10d, r13d
    r10 = t150;

    // 0x140993a24: add r8b, r14b
    r8 = t151;

    // 0x140993a2a: seta al
    rax = t152;

    // 0x140993a34: sete cl
    rcx = t153;

    // 0x140993a37: and r11b, cl
    r11 = t154;

    // 0x140993a3a: or r11b, al
    r11 = t155;

    // 0x140993a3d: add r11b, r8b
    r11 = t156;

    // 0x140993a45: and r10d, eax
    r10 = t157;

    // 0x140993a48: movzx eax, r11b
    rax = t158;

    // 0x140993a4c: shl eax, 0x1e
    rax = t159;

    // 0x140993a4f: or r10d, eax
    r10 = t160;

    // 0x140993a52: imul r10, r12
    r10 = t161;

    // 0x140993a60: imul rax, rdx
    rax = t162;

    // 0x140993a64: add r10, rax
    r10 = t163;

    // 0x140993a67: imul r10, qword ptr [rbp - 0x60]
    r10 = t164;

    // 0x140993a6c: add rsi, r10
    rsi = t165;

    // 0x140993a6f: sub rax, r10
    rax = t166;

    // 0x140993a7c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2794;

    // 0x140993a90: mov r8, rdi
    r8 = v9090;

    // 0x140993aa8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4207;

    // 0x140993aaf: lea r9, [rax + rcx]
    r9 = t167;

    // 0x140993aba: and rcx, rdx
    rcx = t168;

    // 0x140993abd: mov rdi, rcx
    rdi = v9137;

    // 0x140993ac7: add rdx, rdi
    rdx = t169;

    // 0x140993aca: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4259;

    // 0x140993ad1: add rcx, rax
    rcx = t170;

    // 0x140993ad4: add rdx, rax
    rdx = t171;

    // 0x140993ad7: add rax, r8
    rax = t172;

    // 0x140993ada: imul rax, qword ptr [rbp - 0x48]
    rax = v9176;

    // 0x140993adf: add rsi, rax
    rsi = t173;

    // 0x140993ae2: sub r9, rax
    r9 = t174;

    // 0x140993ae5: sub rcx, rax
    rcx = t175;

    // 0x140993ae8: sub rdx, rax
    rdx = t176;

    // 0x140993aeb: mov rax, qword ptr [rbp - 0x28]
    rax = v7467;

    // 0x140993aef: or rax, qword ptr [rbp - 0x40]
    rax = t177;

    // 0x140993af3: imul rax, r9
    rax = t178;

    // 0x140993af7: sub rcx, rax
    rcx = t179;

    // 0x140993afa: imul rcx, qword ptr [rbp - 0x18]
    rcx = v9233;

    // 0x140993aff: sub rdx, rax
    rdx = t180;

    // 0x140993b02: add rax, rcx
    rax = t181;

    // 0x140993b05: sub rdx, rcx
    rdx = t182;

    // 0x140993b08: add rsi, rax
    rsi = t183;

    // 0x140993b0b: sub r9, rax
    r9 = t184;

    // 0x140993b0e: imul rdx, qword ptr [rbp - 0x30]
    rdx = v9261;

    // 0x140993b13: add rsi, rdx
    rsi = t185;

    // 0x140993b16: sub r9, rdx
    r9 = t186;

    // 0x140993b19: imul r9, qword ptr [rbp - 0x50]
    r9 = v9297;

    // 0x140993b1e: add r9, rsi
    r9 = t187;

    // 0x140993b32: mov r8, qword ptr [rbp - 0x178]
    r8 = v4233;

    // 0x140993b39: mov rax, r8
    rax = v9330;

    // 0x140993b3f: mov rcx, rax
    rcx = v9334;

    // 0x140993b4c: mov rax, r8
    rax = v9330;

    // 0x140993b53: add rdx, rax
    rdx = v9345;

    // 0x140993b56: mov rdi, qword ptr [rbp - 0x180]
    rdi = v4220;

    // 0x140993b61: add r12, rdx
    r12 = v9349;

    // 0x140993b6d: mov rax, qword ptr [rbp - 0x38]
    rax = v3903;

    // 0x140993b76: mov rax, qword ptr [rbp - 0xb0]
    rax = v4483;

    // 0x140993b8b: or rax, qword ptr [rbp - 0xa8]
    rax = v9393;

    // 0x140993b92: or rax, rdx
    rax = v9418;

    // 0x140993ba1: mov r13, qword ptr [rbp - 0x20]
    r13 = v2843;

    // 0x140993bb2: mov rsi, rax
    rsi = v9459;

    // 0x140993bbc: mov r15, rax
    r15 = v9483;

    // 0x140993bbf: mov r11, rdx
    r11 = v9484;

    // 0x140993bc2: or r11, rsi
    r11 = v9479;

    // 0x140993bcf: mov rsi, r11
    rsi = v9492;

    // 0x140993bd9: mov r14, rax
    r14 = v9507;

    // 0x140993bdc: mov rbx, rdx
    rbx = v9508;

    // 0x140993bed: add rbx, rax
    rbx = v9518;

    // 0x140993bf0: add rbx, rsi
    rbx = v9503;

    // 0x140993bf3: add r14, rcx
    r14 = v9339;

    // 0x140993c16: mov rax, r8
    rax = v9330;

    // 0x140993c1c: mov r13, rax
    r13 = v9576;

    // 0x140993c2d: add rdx, rax
    rdx = v9585;

    // 0x140993c30: mov rax, rdi
    rax = v9357;

    // 0x140993c37: add rax, rdx
    rax = v9589;

    // 0x140993c3a: mov rsi, rax
    rsi = v9603;

    // 0x140993c4f: mov rax, r15
    rax = v9488;

    // 0x140993c55: add rdx, r9
    rdx = v9619;

    // 0x140993c58: add rdx, r11
    rdx = v9615;

    // 0x140993c5b: add rax, r13
    rax = v9581;

    // 0x140993c6d: add rax, r14
    rax = v9538;

    // 0x140993c88: mov r15, qword ptr [rbp - 0x68]
    r15 = v2794;

    // 0x140993c93: mov rcx, qword ptr [rbp - 0x160]
    rcx = v8419;

    // 0x140993c9a: or rcx, rax
    rcx = v9730;

    // 0x140993cc6: mov r8, qword ptr [rbp - 0x190]
    r8 = v4246;

    // 0x140993ccd: imul rdx, r8
    rdx = t188;

    // 0x140993cd1: add rdx, rcx
    rdx = t189;

    // 0x140993cd4: imul rdx, qword ptr [rbp - 0x60]
    rdx = t190;

    // 0x140993cd9: add rax, rdx
    rax = t191;

    // 0x140993cdc: sub rcx, rdx
    rcx = t192;

    // 0x140993cdf: mov r14, qword ptr [rbp - 0x10]
    r14 = v4920;

    // 0x140993cf4: mov r12, qword ptr [rbp - 0x198]
    r12 = v4285;

    // 0x140993cfb: lea r11, [rcx + r12]
    r11 = t193;

    // 0x140993cff: imul r11, qword ptr [rbp - 0x48]
    r11 = v9817;

    // 0x140993d04: add rax, r11
    rax = t194;

    // 0x140993d11: imul rsi, r8
    rsi = t195;

    // 0x140993d15: lea r9, [rcx + r8]
    r9 = t196;

    // 0x140993d19: sub r9, r11
    r9 = t197;

    // 0x140993d1c: mov rbx, r9
    rbx = v9839;

    // 0x140993d1f: mov r13, qword ptr [rbp - 0x40]
    r13 = v6990;

    // 0x140993d23: imul rbx, r13
    rbx = t198;

    // 0x140993d27: add rsi, rcx
    rsi = t199;

    // 0x140993d2a: sub rsi, r11
    rsi = t200;

    // 0x140993d2d: sub rsi, rbx
    rsi = t201;

    // 0x140993d30: imul rsi, qword ptr [rbp - 0x28]
    rsi = v9871;

    // 0x140993d35: lea r10, [rbx + rsi]
    r10 = t202;

    // 0x140993d39: add rax, r10
    rax = t203;

    // 0x140993d3c: mov rdx, r14
    rdx = v9802;

    // 0x140993d4e: add rdx, rdi
    rdx = v9808;

    // 0x140993d51: add rdx, rcx
    rdx = t204;

    // 0x140993d63: mov r8, qword ptr [rbp - 0x110]
    r8 = v3366;

    // 0x140993d6a: mov r14, qword ptr [rbp - 0x98]
    r14 = v2792;

    // 0x140993d7e: add rdi, rcx
    rdi = t205;

    // 0x140993d81: sub rdx, r11
    rdx = t206;

    // 0x140993d84: sub rdi, r11
    rdi = t207;

    // 0x140993d87: sub rdx, rbx
    rdx = t208;

    // 0x140993d8a: sub rdi, rbx
    rdi = t209;

    // 0x140993d8d: sub rdx, rsi
    rdx = t210;

    // 0x140993d90: sub rdi, rsi
    rdi = t211;

    // 0x140993d93: sub r9, r10
    r9 = t212;

    // 0x140993d96: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7637;

    // 0x140993d9a: imul rdx, rbx
    rdx = v10028;

    // 0x140993d9e: add rax, rdx
    rax = t213;

    // 0x140993da1: sub rdi, rdx
    rdi = t214;

    // 0x140993da4: sub r9, rdx
    r9 = t215;

    // 0x140993da7: mov r11, qword ptr [rbp - 0x30]
    r11 = v8031;

    // 0x140993dab: imul rdi, r11
    rdi = v10066;

    // 0x140993daf: add rax, rdi
    rax = t216;

    // 0x140993db2: sub r9, rdi
    r9 = t217;

    // 0x140993db5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8107;

    // 0x140993db9: imul r9, rdi
    r9 = v10096;

    // 0x140993dbd: add r9, rax
    r9 = t218;

    // 0x140993dd0: mov r8, qword ptr [rbp - 0x78]
    r8 = v7288;

    // 0x140993dd7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3873;

    // 0x140993dde: or rcx, rbx
    rcx = v10052;

    // 0x140993de1: or rcx, r8
    rcx = v10151;

    // 0x140993de4: mov rax, rcx
    rax = v10158;

    // 0x140993de7: mov r8, rcx
    r8 = v10158;

    // 0x140993ded: mov r9, rdi
    r9 = v10104;

    // 0x140993dfd: imul rcx, rax
    rcx = v10185;

    // 0x140993e0e: imul rdx, qword ptr [rbp - 0x88]
    rdx = v4272;

    // 0x140993e43: add rsi, r12
    rsi = t219;

    // 0x140993e46: add rsi, rdx
    rsi = t220;

    // 0x140993e56: imul rsi, rax
    rsi = v10238;

    // 0x140993e5a: add rdx, rsi
    rdx = t221;

    // 0x140993e71: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v4311;

    // 0x140993e78: sub rsi, rcx
    rsi = t222;

    // 0x140993e85: add rdx, rsi
    rdx = t223;

    // 0x140993e8a: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v7867;

    // 0x140993e9c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v7683;

    // 0x140993ea5: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v2813;

    // 0x140993eac: mov r14, r9
    r14 = v10176;

    // 0x140993eaf: or rsi, r9
    rsi = v10176;

    // 0x140993eb2: or rsi, rdi
    rsi = v10339;

    // 0x140993eb5: imul rsi, rdx
    rsi = v10300;

    // 0x140993ec6: add rdx, rsi
    rdx = v10353;

    // 0x140993ed0: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9113;

    // 0x140993ee0: or rsi, r13
    rsi = v9849;

    // 0x140993ee3: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2856;

    // 0x140993eea: mov rcx, rdi
    rcx = v10411;

    // 0x140993eed: mov r9, qword ptr [rbp - 0x168]
    r9 = v6137;

    // 0x140993ef7: imul rsi, rcx
    rsi = t224;

    // 0x140993efb: add r9, rsi
    r9 = t225;

    // 0x140993f0c: mov r15, rdi
    r15 = v10411;

    // 0x140993f0f: sub rdx, r9
    rdx = t226;

    // 0x140993f12: imul rdx, qword ptr [rbp - 0x28]
    rdx = v10445;

    // 0x140993f17: add rsi, rdx
    rsi = t227;

    // 0x140993f1a: sub rcx, rsi
    rcx = t228;

    // 0x140993f1d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4920;

    // 0x140993f21: sub rdi, r9
    rdi = t226;

    // 0x140993f32: sub r10, r9
    r10 = t226;

    // 0x140993f35: lea rsi, [r9 + rdx]
    rsi = t229;

    // 0x140993f39: sub rdi, rdx
    rdi = t230;

    // 0x140993f3c: sub r10, rdx
    r10 = t231;

    // 0x140993f3f: imul rcx, rbx
    rcx = v10465;

    // 0x140993f43: add rsi, rcx
    rsi = t232;

    // 0x140993f46: mov rdx, rdi
    rdx = v10499;

    // 0x140993f49: sub rdx, rcx
    rdx = t233;

    // 0x140993f4c: sub r10, rcx
    r10 = t234;

    // 0x140993f4f: imul rdx, r11
    rdx = v10529;

    // 0x140993f53: add rsi, rdx
    rsi = t235;

    // 0x140993f56: sub r10, rdx
    r10 = t236;

    // 0x140993f59: imul r10, r14
    r10 = v10557;

    // 0x140993f5d: add r10, rsi
    r10 = t237;

    // 0x140993f6a: imul rcx, rax
    rcx = v10577;

    // 0x140993f91: imul rcx, rax
    rcx = v10608;

    // 0x140993fbc: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v4350;

    // 0x140993fc3: imul rdi, r9
    rdi = t238;

    // 0x140993fc7: imul r8, r9
    r8 = v10643;

    // 0x140993fd9: imul rdx, r8
    rdx = t239;

    // 0x140993fdd: add rdx, rdi
    rdx = t240;

    // 0x140993fe0: imul r8, rcx
    r8 = t241;

    // 0x140993fe4: imul rsi, r9
    rsi = t242;

    // 0x140993ff2: imul rcx, r9
    rcx = t243;

    // 0x140993ff6: add rsi, r15
    rsi = v10673;

    // 0x140993ff9: add rsi, r8
    rsi = t244;

    // 0x140993ffc: add rcx, r8
    rcx = t245;

    // 0x140993fff: imul rsi, r11
    rsi = v10691;

    // 0x140994003: add rdx, rsi
    rdx = t246;

    // 0x140994006: sub rcx, rsi
    rcx = t247;

    // 0x140994009: imul rcx, r14
    rcx = v10719;

    // 0x14099400d: add rcx, rdx
    rcx = t248;

    // 0x14099401e: imul rdx, rax
    rdx = v10750;

    // 0x14099402f: imul rax, qword ptr [rbp - 0x1d0]
    rax = v4363;

    // 0x140994045: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v4389;

    // 0x14099404c: mov r11, rdi
    r11 = v10783;

    // 0x14099405d: mov rax, rdi
    rax = v10783;

    // 0x140994063: mov r9, rax
    r9 = v10795;

    // 0x140994066: add rdx, r11
    rdx = v10787;

    // 0x140994069: mov r12, qword ptr [rbp - 0x1e0]
    r12 = v4376;

    // 0x140994074: add r13, rdx
    r13 = v10802;

    // 0x140994077: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9459;

    // 0x14099407e: mov rax, rcx
    rax = v10824;

    // 0x140994084: mov r15, rax
    r15 = v10828;

    // 0x140994087: mov rsi, rdx
    rsi = v10829;

    // 0x14099408e: or rsi, rcx
    rsi = v10837;

    // 0x14099409b: mov r11, rsi
    r11 = v10841;

    // 0x1409940b3: mov r14, rax
    r14 = v10862;

    // 0x1409940b6: mov rbx, rdx
    rbx = v10863;

    // 0x1409940b9: add rbx, rcx
    rbx = v10858;

    // 0x1409940bc: add rbx, r11
    rbx = v10852;

    // 0x1409940bf: add r14, r9
    r14 = v10800;

    // 0x1409940cf: mov rax, rdi
    rax = v10783;

    // 0x1409940d5: mov r13, rax
    r13 = v10907;

    // 0x1409940e6: add rdx, rax
    rdx = v10916;

    // 0x1409940e9: mov rax, r12
    rax = v10810;

    // 0x1409940f0: add rax, rdx
    rax = v10920;

    // 0x1409940f3: mov r9, rax
    r9 = v10934;

    // 0x140994108: mov rax, r15
    rax = v10833;

    // 0x14099410e: add rdx, r8
    rdx = v10950;

    // 0x140994111: add rdx, rsi
    rdx = v10946;

    // 0x140994114: add rax, r13
    rax = v10912;

    // 0x14099411a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9565;

    // 0x140994126: add rax, r14
    rax = v10887;

    // 0x14099412c: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v5555;

    // 0x140994133: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v5717;

    // 0x14099413a: mov rdi, qword ptr [rbp - 0x188]
    rdi = v6277;

    // 0x140994145: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2856;

    // 0x14099415e: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3652;

    // 0x140994167: mov r8, rsi
    r8 = v11068;

    // 0x14099416e: or rbx, r8
    rbx = v11042;

    // 0x140994181: mov r12, qword ptr [rbp - 0x1f0]
    r12 = v3722;

    // 0x14099419c: or rbx, r8
    rbx = v11134;

    // 0x14099419f: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v8789;

    // 0x1409941f4: mov r8, r15
    r8 = v11168;

    // 0x140994210: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3652;

    // 0x140994224: or r11, r8
    r11 = v11201;

    // 0x140994233: mov r8, qword ptr [rbp - 0x118]
    r8 = v2673;

    // 0x14099423a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8129;

    // 0x140994241: mov rdi, qword ptr [rbp - 0x90]
    rdi = v9309;

    // 0x14099424c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9681;

    // 0x140994254: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9700;

    // 0x14099425f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v10110;

    // 0x14099426a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v10201;

    // 0x140994275: mov rdi, qword ptr [rbp - 0x98]
    rdi = v10260;

    // 0x140994283: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10367;

    // 0x140994298: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10593;

    // 0x1409942a3: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10624;

    // 0x1409942ae: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10731;

    // 0x1409942b9: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10766;

    // 0x1409942f9: or r11, rax
    r11 = v11547;

    // 0x140994312: sub r14, r11
    r14 = v11178;

    // 0x14099431f: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4402;

    // 0x140994326: imul rdx, rdi
    rdx = t249;

    // 0x14099432a: lea rax, [r14 + rdi]
    rax = t250;

    // 0x140994335: and rdi, rcx
    rdi = t251;

    // 0x140994338: mov r9, qword ptr [rbp - 0x68]
    r9 = v2794;

    // 0x140994348: add rsi, rdi
    rsi = t252;

    // 0x14099434b: mov r8, qword ptr [rbp - 0xf0]
    r8 = v9090;

    // 0x140994355: add rdx, r14
    rdx = t253;

    // 0x140994358: mov rcx, r9
    rcx = v11613;

    // 0x140994361: mov rdi, qword ptr [rbp - 0x110]
    rdi = v9962;

    // 0x14099436b: add rsi, r14
    rsi = t254;

    // 0x140994371: imul r8, qword ptr [rbp - 0x48]
    r8 = v11644;

    // 0x140994376: sub rax, r8
    rax = t255;

    // 0x140994379: mov rcx, rax
    rcx = v11706;

    // 0x14099437c: imul rcx, qword ptr [rbp - 0x40]
    rcx = t256;

    // 0x140994381: sub rdx, r8
    rdx = t257;

    // 0x140994384: sub rdx, rcx
    rdx = t258;

    // 0x140994387: imul rdx, qword ptr [rbp - 0x28]
    rdx = v11728;

    // 0x14099438c: sub rsi, r8
    rsi = t259;

    // 0x14099438f: sub rsi, rcx
    rsi = t260;

    // 0x140994392: sub rsi, rdx
    rsi = t261;

    // 0x140994398: sub rdi, rcx
    rdi = t262;

    // 0x14099439b: sub rdi, rdx
    rdi = t263;

    // 0x14099439e: add rdx, rcx
    rdx = t264;

    // 0x1409943a1: add r11, rbx
    r11 = v11184;

    // 0x1409943a7: sub rax, rdx
    rax = t265;

    // 0x1409943aa: add r11, rdx
    r11 = t266;

    // 0x1409943ad: imul rsi, qword ptr [rbp - 0x18]
    rsi = v11756;

    // 0x1409943b2: mov rcx, rdi
    rcx = v11780;

    // 0x1409943b5: sub rcx, rsi
    rcx = t267;

    // 0x1409943b8: sub rax, rsi
    rax = t268;

    // 0x1409943bb: add r11, rsi
    r11 = t269;

    // 0x1409943be: imul rcx, qword ptr [rbp - 0x30]
    rcx = v11834;

    // 0x1409943c3: sub rax, rcx
    rax = t270;

    // 0x1409943c6: add r11, rcx
    r11 = t271;

    // 0x1409943c9: mov r12, qword ptr [rbp - 0x50]
    r12 = v8107;

    // 0x1409943cd: imul rax, r12
    rax = v11862;

    // 0x1409943d1: add r11, rax
    r11 = t272;

    // 0x1409943de: mov r13, qword ptr [rbp - 0x1f8]
    r13 = v4428;

    // 0x1409943e5: mov rcx, r13
    rcx = v11894;

    // 0x1409943f6: mov rax, r13
    rax = v11894;

    // 0x1409943fc: mov r10, rax
    r10 = v11906;

    // 0x1409943ff: add rdx, rcx
    rdx = v11898;

    // 0x140994402: mov r15, qword ptr [rbp - 0x200]
    r15 = v4415;

    // 0x14099440d: add rdi, rdx
    rdi = v11913;

    // 0x140994410: mov rax, qword ptr [rbp - 0xb0]
    rax = v9459;

    // 0x140994417: mov rsi, rax
    rsi = v11935;

    // 0x140994421: mov r9, rax
    r9 = v11943;

    // 0x140994424: mov rcx, rdx
    rcx = v11944;

    // 0x140994427: or rcx, rsi
    rcx = v11939;

    // 0x140994434: mov r14, rcx
    r14 = v11952;

    // 0x14099443e: mov r8, rax
    r8 = v11967;

    // 0x140994441: mov rsi, rdx
    rsi = v11968;

    // 0x140994452: add rsi, rax
    rsi = v11978;

    // 0x140994455: add rsi, r14
    rsi = v11963;

    // 0x140994458: add r8, r10
    r8 = v11911;

    // 0x140994476: mov rax, r13
    rax = v11894;

    // 0x14099447c: mov rdi, rax
    rdi = v12024;

    // 0x14099447f: add rdx, r10
    rdx = v12016;

    // 0x140994482: mov rax, r15
    rax = v11921;

    // 0x140994489: add rax, rdx
    rax = v12031;

    // 0x14099448c: mov r10, rax
    r10 = v12045;

    // 0x14099449d: mov rax, r9
    rax = v11948;

    // 0x1409944a7: add rdx, rbx
    rdx = v12068;

    // 0x1409944aa: add rdx, rcx
    rdx = v12057;

    // 0x1409944ad: add rax, rdi
    rax = v12029;

    // 0x1409944b3: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2673;

    // 0x1409944c1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9565;

    // 0x1409944cd: add rax, r8
    rax = v11998;

    // 0x1409944d3: mov r11, rdi
    r11 = v12104;

    // 0x1409944ee: sub rax, qword ptr [rbp - 0xa0]
    rax = v12167;

    // 0x1409944f5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7467;

    // 0x1409944f9: imul rax, rsi
    rax = v12169;

    // 0x1409944fd: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7977;

    // 0x140994528: imul rcx, r12
    rcx = v12195;

    // 0x140994540: mov r8, qword ptr [rbp - 0x48]
    r8 = v6914;

    // 0x140994544: imul rax, r8
    rax = v12244;

    // 0x140994552: imul r8, rcx
    r8 = v12252;

    // 0x140994563: imul rcx, qword ptr [rbp - 0x40]
    rcx = t273;

    // 0x140994568: sub r8, rcx
    r8 = t274;

    // 0x140994575: add rdx, r8
    rdx = t275;

    // 0x140994578: imul rdx, rsi
    rdx = v12282;

    // 0x14099457c: sub r8, rdx
    r8 = t276;

    // 0x140994589: add rsi, r8
    rsi = t277;

    // 0x14099458c: imul rsi, qword ptr [rbp - 0x18]
    rsi = v12304;

    // 0x140994591: sub r8, rsi
    r8 = t278;

    // 0x14099459e: add rdi, r8
    rdi = t279;

    // 0x1409945a1: imul rdi, qword ptr [rbp - 0x30]
    rdi = v12326;

    // 0x1409945a6: sub r8, rdi
    r8 = t280;

    // 0x1409945a9: mov r9, r8
    r9 = v12338;

    // 0x1409945b6: add r8, r9
    r8 = t281;

    // 0x1409945b9: imul r8, r12
    r8 = v12350;

    // 0x1409945c4: add rax, rcx
    rax = t282;

    // 0x1409945c7: add rax, rdx
    rax = t283;

    // 0x1409945ca: add rax, rsi
    rax = t284;

    // 0x1409945cd: add rax, rdi
    rax = t285;

    // 0x1409945d0: add rax, r8
    rax = t286;

    // 0x1409945dd: add rcx, rax
    rcx = t287;

    // 0x1409945e0: add rcx, qword ptr [rbp - 0x58]
    rcx = t288;

    // 0x1409945e4: mov r12, r11
    r12 = v12143;

    // 0x1409945ee: pop rbp
    rbp = v2057;

    // 0x14217fdd6: mov rbp, rsp
    rbp = v12443;

    // 0x14217fdd9: sub rsp, 0x2e0
    rsp = 0x7fff001feb50;

    // 0x14217fde0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14217fde8: mov r9d, dword ptr [r12 + 0x170]
    r9 = t289;

    // 0x14217fdf7: mov r15, qword ptr [r12 + 0x198]
    r15 = v12225;

    // 0x14217fe3a: mov r8, rdi
    r8 = v12537;

    // 0x14217fe44: mov rcx, r10
    rcx = v12541;

    // 0x14217fe4a: mov rdx, rcx
    rdx = v12545;

    // 0x14217fe5d: imul rdi, r8
    rdi = v12565;

    // 0x14217fe61: mov r11, r8
    r11 = v12539;

    // 0x14217feba: imul rdx, r9
    rdx = t290;

    // 0x14217febe: add rdx, qword ptr [r12 + 0x158]
    rdx = t291;

    // 0x14217fecd: mov rdx, qword ptr [r12]
    rdx = v11316;

    // 0x14217fed8: mov r14, qword ptr [r12 + 8]
    r14 = v11329;

    // 0x14217fedd: mov rdx, qword ptr [r12 + 0x18]
    rdx = v11355;

    // 0x14217fee9: mov rdx, qword ptr [r12 + 0x10]
    rdx = v11342;

    // 0x14217ff01: mov rdx, qword ptr [r12 + 0x50]
    rdx = v11381;

    // 0x14217ff0a: mov rdx, qword ptr [r12 + 0x88]
    rdx = v11394;

    // 0x14217ff19: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14217ff28: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v11407;

    // 0x14217ff37: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v10569;

    // 0x14217ff43: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14217ff4b: mov rdi, qword ptr [r12 + 0x128]
    rdi = v11444;

    // 0x14217ff5a: mov rdi, qword ptr [r12 + 0x150]
    rdi = v11457;

    // 0x14217ff69: mov rdi, qword ptr [r12 + 0x168]
    rdi = v11011;

    // 0x14217ff78: mov rdi, qword ptr [r12 + 0x160]
    rdi = v11003;

    // 0x14217ff87: mov rdi, qword ptr [r12 + 0x180]
    rdi = v12135;

    // 0x14217ff96: mov rdi, qword ptr [r12 + 0x178]
    rdi = v12127;

    // 0x14217ffc1: mov rdi, rcx
    rdi = v12545;

    // 0x14217ffd4: imul r8, r11
    r8 = v12929;

    // 0x142180009: mov rdi, rcx
    rdi = v12545;

    // 0x14218001c: imul r8, r11
    r8 = v13002;

    // 0x14218005e: mov rdi, r10
    rdi = v12541;

    // 0x142180071: imul r8, r11
    r8 = v13091;

    // 0x14218008c: mov rsi, rcx
    rsi = v12545;

    // 0x1421800c1: mov rsi, qword ptr [rsi + r8]
    rsi = v13041;

    // 0x1421800d2: imul r9, rsi
    r9 = v13143;

    // 0x1421800e6: movdqu xmm0, xmmword ptr [r8 + rdi]
    zmm0 = 0xc16aa312603a5ee6;

    // 0x1421800f9: mov r8, rcx
    r8 = v12545;

    // 0x14218010c: imul r9, rsi
    r9 = v13246;

    // 0x142180138: mov r8, rcx
    r8 = v12545;

    // 0x14218014b: imul r9, rsi
    r9 = v13310;

    // 0x142180183: imul r8, rsi
    r8 = v13368;

    // 0x142180197: movdqu xmm1, xmmword ptr [rax + rdi]
    zmm1 = 0xc16aa312603a5ee6;

    // 0x1421801bf: sub rdx, r10
    rdx = t292;

    // 0x1421801c2: add rdx, rax
    rdx = t293;

    // 0x1421801cf: add rax, rdx
    rax = t294;

    // 0x1421801d2: imul rax, rcx
    rax = v13457;

    // 0x142180203: mov r8, rsi
    r8 = v13548;

    // 0x142180210: mov rdi, r14
    rdi = v12701;

    // 0x142180213: xor rdi, rsi
    rdi = t295;

    // 0x142180216: imul rdi, rsi
    rdi = t296;

    // 0x14218021a: mov rcx, rdi
    rcx = v13569;

    // 0x14218021d: shr rcx, 0x3c
    rcx = t297;

    // 0x142180221: mov rax, rdi
    rax = v13569;

    // 0x142180224: shr rax, 0x20
    rax = t298;

    // 0x142180228: shr rax, cl
    rax = t299;

    // 0x142180239: xor rax, rdi
    rax = t300;

    // 0x14218023c: imul rax, rsi
    rax = t301;

    // 0x14218024a: mov rsi, r14
    rsi = v12701;

    // 0x14218024d: xor rsi, rdx
    rsi = t302;

    // 0x142180250: imul rsi, rdx
    rsi = t303;

    // 0x142180254: mov rcx, rsi
    rcx = v13645;

    // 0x142180257: shr rcx, 0x3c
    rcx = t304;

    // 0x14218025b: mov r10, rsi
    r10 = v13645;

    // 0x14218025e: shr r10, 0x20
    r10 = t305;

    // 0x142180262: shr r10, cl
    r10 = t306;

    // 0x14218026f: mov r8, r14
    r8 = v12701;

    // 0x142180272: xor r8, rdi
    r8 = t307;

    // 0x142180275: imul r8, rdi
    r8 = t308;

    // 0x142180279: mov rcx, r8
    rcx = v13685;

    // 0x14218027c: shr rcx, 0x3c
    rcx = t309;

    // 0x142180280: mov r9, r8
    r9 = v13685;

    // 0x142180283: shr r9, 0x20
    r9 = t310;

    // 0x142180287: shr r9, cl
    r9 = t311;

    // 0x14218028a: xor r10, rsi
    r10 = t312;

    // 0x14218028d: imul r10, rdx
    r10 = t313;

    // 0x142180291: xor r9, r8
    r9 = t314;

    // 0x142180294: imul r9, rdi
    r9 = t315;

    // 0x142180298: xor r10, rax
    r10 = t316;

    // 0x1421802ac: add rdx, r10
    rdx = t317;

    // 0x1421802af: xor r9, rax
    r9 = t318;

    // 0x1421802be: xor rdi, r9
    rdi = t319;

    // 0x1421802c1: setne cl
    rcx = t320;

    // 0x1421802d9: mov r8, r14
    r8 = v12701;

    // 0x1421802dc: xor r8, rsi
    r8 = t321;

    // 0x1421802df: imul r8, rsi
    r8 = t322;

    // 0x1421802e3: mov rcx, r8
    rcx = v13822;

    // 0x1421802e6: shr rcx, 0x3c
    rcx = t323;

    // 0x1421802ea: mov r9, r8
    r9 = v13822;

    // 0x1421802ed: shr r9, 0x20
    r9 = t324;

    // 0x1421802f1: shr r9, cl
    r9 = t325;

    // 0x1421802f4: xor r9, r8
    r9 = t326;

    // 0x1421802f7: imul r9, rsi
    r9 = t327;

    // 0x1421802fb: xor r9, rax
    r9 = t328;

    // 0x14218030a: xor rcx, r9
    rcx = t329;

    // 0x14218030d: setne sil
    rsi = t330;

    // 0x14218031a: or rcx, rdi
    rcx = t331;

    // 0x14218031d: sete sil
    rsi = t332;

    // 0x14218032b: xor r14, rdi
    r14 = t333;

    // 0x14218032e: imul r14, rdi
    r14 = t334;

    // 0x142180332: mov rcx, r14
    rcx = v13923;

    // 0x142180335: shr rcx, 0x3c
    rcx = t335;

    // 0x142180339: mov r9, r14
    r9 = v13923;

    // 0x14218033c: shr r9, 0x20
    r9 = t336;

    // 0x142180340: shr r9, cl
    r9 = t337;

    // 0x142180343: xor r9, r14
    r9 = t338;

    // 0x142180346: imul r9, rdi
    r9 = t339;

    // 0x14218034a: xor r9, rax
    r9 = t340;

    // 0x14218035c: setne cl
    rcx = t341;

    // 0x14218036b: sete al
    rax = t342;

    // 0x14218036e: and eax, esi
    rax = t343;

    // 0x142180377: imul rdx, rax
    rdx = t344;

    // 0x142180399: sub rcx, rdx
    rcx = t345;

    // 0x14218039c: imul rcx, rax
    rcx = v14060;

    // 0x1421803a0: add rcx, rdx
    rcx = t346;

    // 0x1421803a7: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x1421803ac: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x1421803b6: mov rcx, r10
    rcx = v14095;

    // 0x1421803c7: mov rsi, rax
    rsi = v14115;

    // 0x1421803ca: mov r11, rax
    r11 = v14115;

    // 0x1421803db: mov rax, r10
    rax = v14095;

    // 0x1421803e2: mov rdi, r11
    rdi = v14119;

    // 0x142180407: mov rdx, r11
    rdx = v14119;

    // 0x142180413: mov rsi, r10
    rsi = v14095;

    // 0x14218043b: mov rax, r11
    rax = v14119;

    // 0x142180442: mov rdx, r10
    rdx = v14095;

    // 0x14218054b: mov r9, r11
    r9 = v14119;

    // 0x14218058a: mov rax, r14
    rax = v14425;

    // 0x142180591: mov r11, r8
    r11 = v14429;

    // 0x1421805a8: mov rax, rcx
    rax = v14895;

    // 0x1421805af: or r15, rax
    r15 = v14849;

    // 0x1421805b2: mov rax, r10
    rax = v14095;

    // 0x1421805c4: mov rbx, r9
    rbx = v14753;

    // 0x1421805c7: mov rdx, r9
    rdx = v14753;

    // 0x1421805d5: mov rax, r10
    rax = v14095;

    // 0x1421805d8: mov r9, r10
    r9 = v14095;

    // 0x1421805e6: mov rdi, r14
    rdi = v14425;

    // 0x1421805ed: mov r10, rbx
    r10 = v14940;

    // 0x1421805f0: mov rax, rbx
    rax = v14940;

    // 0x1421805f7: mov r13, r8
    r13 = v14429;

    // 0x142180641: mov rdi, rcx
    rdi = v15115;

    // 0x142180655: or r15, rdi
    r15 = v15128;

    // 0x142180695: or r15, rcx
    r15 = v15231;

    // 0x142180698: mov r12, r14
    r12 = v14425;

    // 0x1421806a2: mov rdi, r14
    rdi = v14425;

    // 0x1421806a9: mov r14, r8
    r14 = v14429;

    // 0x1421806b0: mov rcx, r8
    rcx = v14429;

    // 0x1421806c0: mov rdi, r8
    rdi = v15299;

    // 0x1421806d4: or r15, rdi
    r15 = v15312;

    // 0x1421806e0: mov rdi, r12
    rdi = v15245;

    // 0x1421806e7: mov r11, r14
    r11 = v15267;

    // 0x142180721: or r15, rcx
    r15 = v15438;

    // 0x14218073c: mov rdi, r8
    rdi = v15491;

    // 0x142180750: or r15, rdi
    r15 = v15504;

    // 0x142180765: mov r9, rax
    r9 = v14999;

    // 0x14218079f: or r15, rcx
    r15 = v15632;

    // 0x1421807ac: mov rdi, r15
    rdi = v15639;

    // 0x1421807b6: mov rcx, rdi
    rcx = v15657;

    // 0x1421807bd: mov r8, rdi
    r8 = v15657;

    // 0x1421807dc: mov rdi, r15
    rdi = v15639;

    // 0x1421807e6: mov rcx, rdi
    rcx = v15719;

    // 0x1421807ed: mov r11, rdi
    r11 = v15719;

    // 0x142180808: mov rcx, qword ptr [rbp - 0x98]
    rcx = v12481;

    // 0x142180828: mov r14, qword ptr [rbp - 0x160]
    r14 = v13276;

    // 0x142180848: mov r13, r14
    r13 = v15812;

    // 0x14218086b: mov rax, qword ptr [rbp - 0x120]
    rax = v14915;

    // 0x14218091c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v14429;

    // 0x142180925: mov r12, qword ptr [rbp - 0xb0]
    r12 = v14425;

    // 0x142180947: mov r11, r9
    r11 = v15551;

    // 0x142180955: mov r13, qword ptr [rbp - 0x28]
    r13 = v14968;

    // 0x142180969: mov rax, rdi
    rax = v16226;

    // 0x142180974: mov r10, r12
    r10 = v16237;

    // 0x142180977: mov rsi, r12
    rsi = v16237;

    // 0x1421809b1: mov rbx, r14
    rbx = v16436;

    // 0x1421809bb: mov rcx, rbx
    rcx = v16454;

    // 0x1421809c2: mov r12, rbx
    r12 = v16454;

    // 0x1421809dd: mov rdi, r14
    rdi = v16436;

    // 0x1421809e7: mov rcx, rdi
    rcx = v16505;

    // 0x1421809ee: mov rdx, rdi
    rdx = v16505;

    // 0x142180a19: mov rdi, qword ptr [rbp - 0x50]
    rdi = v14429;

    // 0x142180a2b: mov r10, rsi
    r10 = v16356;

    // 0x142180a9a: mov rax, r10
    rax = v16623;

    // 0x142180aa1: mov r11, rdi
    r11 = v16587;

    // 0x142180aa4: mov rcx, rdi
    rcx = v16587;

    // 0x142180aca: mov rax, r10
    rax = v16623;

    // 0x142180ad1: mov rdi, r11
    rdi = v16846;

    // 0x142180ad4: mov r9, r11
    r9 = v16846;

    // 0x142180b59: mov rdi, qword ptr [rbp - 0x28]
    rdi = v14968;

    // 0x142180b5d: mov rax, rdi
    rax = v17150;

    // 0x142180b64: mov r11, qword ptr [rbp - 0x48]
    r11 = v15551;

    // 0x142180b68: mov rcx, r11
    rcx = v17161;

    // 0x142180b77: mov rax, r8
    rax = v17182;

    // 0x142180b7e: or rsi, rax
    rsi = v17143;

    // 0x142180b89: mov rax, rdi
    rax = v17150;

    // 0x142180b90: mov rdi, r11
    rdi = v17161;

    // 0x142180bc7: or rsi, rax
    rsi = v17312;

    // 0x142180bd4: mov r13, qword ptr [rbp - 0x160]
    r13 = v13276;

    // 0x142180be6: mov rcx, rdi
    rcx = v17356;

    // 0x142180bfa: or rsi, rcx
    rsi = v17369;

    // 0x142180c3d: or rsi, rax
    rsi = v17488;

    // 0x142180c40: mov rax, r9
    rax = v16927;

    // 0x142180c47: mov r8, r10
    r8 = v16623;

    // 0x142180c4a: mov rdx, r10
    rdx = v16623;

    // 0x142180c59: mov rax, r10
    rax = v17532;

    // 0x142180c6d: or rsi, rax
    rsi = v17545;

    // 0x142180c74: mov rdi, qword ptr [rbp - 0x48]
    rdi = v15551;

    // 0x142180c7c: mov rdi, r8
    rdi = v17511;

    // 0x142180c83: mov r8, qword ptr [rbp - 0x28]
    r8 = v14968;

    // 0x142180cc3: or rsi, rax
    rsi = v17677;

    // 0x142180cc6: mov rdx, r13
    rdx = v17337;

    // 0x142180cd5: mov rax, r8
    rax = v17705;

    // 0x142180ce9: or rsi, rax
    rsi = v17718;

    // 0x142180d2b: or rsi, rax
    rsi = v17817;

    // 0x142180d38: mov rdx, rsi
    rdx = v17844;

    // 0x142180d42: mov rcx, rdx
    rcx = v17862;

    // 0x142180d49: mov r8, rdx
    r8 = v17862;

    // 0x142180d64: mov rdi, rsi
    rdi = v17844;

    // 0x142180d6e: mov rcx, rdi
    rcx = v17913;

    // 0x142180d75: mov rax, rdi
    rax = v17913;

    // 0x142180da0: mov rdi, r8
    rdi = v17974;

    // 0x142180da3: sub rdi, qword ptr [rbp - 0x10]
    rdi = t347;

    // 0x142180db1: mov r11, qword ptr [rbp - 0x60]
    r11 = v12742;

    // 0x142180db5: mov r9, r11
    r9 = v18005;

    // 0x142180db8: xor r9, r8
    r9 = t348;

    // 0x142180dbb: imul r9, r8
    r9 = t349;

    // 0x142180dbf: mov rcx, r9
    rcx = v18016;

    // 0x142180dc2: shr rcx, 0x3c
    rcx = t350;

    // 0x142180dc6: mov rdx, r9
    rdx = v18016;

    // 0x142180dc9: shr rdx, 0x20
    rdx = t351;

    // 0x142180dcd: shr rdx, cl
    rdx = t352;

    // 0x142180dda: add rcx, rdi
    rcx = t353;

    // 0x142180de1: xor rdx, r9
    rdx = t354;

    // 0x142180de4: imul rdx, r8
    rdx = t355;

    // 0x142180df2: mov r8, r11
    r8 = v18005;

    // 0x142180df5: xor r8, rdi
    r8 = t356;

    // 0x142180df8: imul r8, rdi
    r8 = t357;

    // 0x142180dfc: mov rcx, r8
    rcx = v18088;

    // 0x142180dff: shr rcx, 0x3c
    rcx = t358;

    // 0x142180e03: mov r9, r8
    r9 = v18088;

    // 0x142180e06: shr r9, 0x20
    r9 = t359;

    // 0x142180e0a: shr r9, cl
    r9 = t360;

    // 0x142180e0d: xor r9, r8
    r9 = t361;

    // 0x142180e10: imul r9, rdi
    r9 = t362;

    // 0x142180e14: xor r9, rdx
    r9 = t363;

    // 0x142180e21: xor rcx, r9
    rcx = t364;

    // 0x142180e24: mov r13, rcx
    r13 = v18137;

    // 0x142180e38: mov r8, r11
    r8 = v18005;

    // 0x142180e3b: mov r10, r11
    r10 = v18005;

    // 0x142180e3e: xor r8, rdi
    r8 = t365;

    // 0x142180e41: imul r8, rdi
    r8 = t366;

    // 0x142180e45: mov rcx, r8
    rcx = v18170;

    // 0x142180e48: shr rcx, 0x3c
    rcx = t367;

    // 0x142180e4c: mov r9, r8
    r9 = v18170;

    // 0x142180e4f: shr r9, 0x20
    r9 = t368;

    // 0x142180e53: shr r9, cl
    r9 = t369;

    // 0x142180e56: xor r9, r8
    r9 = t370;

    // 0x142180e59: imul r9, rdi
    r9 = t371;

    // 0x142180e5d: xor r9, rdx
    r9 = t372;

    // 0x142180e6c: xor r11, r9
    r11 = t373;

    // 0x142180e6f: sete cl
    rcx = t374;

    // 0x142180e82: mov r8, r10
    r8 = v18161;

    // 0x142180e85: xor r8, rdi
    r8 = t375;

    // 0x142180e88: imul r8, rdi
    r8 = t376;

    // 0x142180e8c: mov rcx, r8
    rcx = v18253;

    // 0x142180e8f: shr rcx, 0x3c
    rcx = t377;

    // 0x142180e93: mov r9, r8
    r9 = v18253;

    // 0x142180e96: shr r9, 0x20
    r9 = t378;

    // 0x142180e9a: shr r9, cl
    r9 = t379;

    // 0x142180e9d: xor r9, r8
    r9 = t380;

    // 0x142180ea0: imul r9, rdi
    r9 = t381;

    // 0x142180ea4: xor r9, rdx
    r9 = t382;

    // 0x142180eb1: xor rcx, r9
    rcx = t383;

    // 0x142180ebb: or r11, r13
    r11 = t384;

    // 0x142180ebe: or r11, rcx
    r11 = t385;

    // 0x142180ec1: setne dl
    rdx = t386;

    // 0x142180ece: mov r8, r14
    r8 = v16436;

    // 0x142180ed8: mov rcx, r8
    rcx = v18347;

    // 0x142180edf: mov r9, r8
    r9 = v18347;

    // 0x142180ef0: and dl, byte ptr [rbp - 0x88]
    rdx = t387;

    // 0x142180ef6: mov r10, qword ptr [rbp - 0xb8]
    r10 = v16541;

    // 0x142180f27: mov r9, r14
    r9 = v16436;

    // 0x142180f31: mov rcx, r9
    rcx = v18442;

    // 0x142180f38: mov r11, r9
    r11 = v18442;

    // 0x142180f7c: mov rcx, r14
    rcx = v18526;

    // 0x142180f83: mov r9, r14
    r9 = v18526;

    // 0x142180fbf: mov r8, r15
    r8 = v15639;

    // 0x142180fc9: mov rcx, r8
    rcx = v18619;

    // 0x142180fd0: mov r9, r8
    r9 = v18619;

    // 0x142180fea: mov r11, qword ptr [rbp - 0x68]
    r11 = v15693;

    // 0x142181022: mov rdi, rsi
    rdi = v17844;

    // 0x14218102c: mov rcx, rdi
    rcx = v18741;

    // 0x142181033: mov r8, rdi
    r8 = v18741;

    // 0x14218103a: shr r8, cl
    r8 = v18756;

    // 0x142181076: mov rdi, rsi
    rdi = v17844;

    // 0x142181080: mov rcx, rdi
    rcx = v18847;

    // 0x142181087: mov r8, rdi
    r8 = v18847;

    // 0x1421810da: mov rcx, rsi
    rcx = v18963;

    // 0x1421810e1: mov r8, rsi
    r8 = v18963;

    // 0x142181113: mov rdi, rcx
    rdi = v19043;

    // 0x142181124: mov rsi, r15
    rsi = v15639;

    // 0x14218112e: mov rcx, rsi
    rcx = v19069;

    // 0x142181135: mov r8, rsi
    r8 = v19069;

    // 0x142181186: mov rcx, r15
    rcx = v19178;

    // 0x14218118d: mov r8, r15
    r8 = v19178;

    // 0x1421811d6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v12781;

    // 0x1421811dd: mov r11, rdx
    r11 = v19285;

    // 0x1421811e0: xor r11, r9
    r11 = t388;

    // 0x1421811e3: imul r11, r9
    r11 = t389;

    // 0x1421811e7: mov rcx, r11
    rcx = v19296;

    // 0x1421811ea: shr rcx, 0x3c
    rcx = t390;

    // 0x1421811ee: mov rsi, r11
    rsi = v19296;

    // 0x1421811f1: shr rsi, 0x20
    rsi = t391;

    // 0x1421811f5: shr rsi, cl
    rsi = t392;

    // 0x142181202: mov rbx, rdx
    rbx = v19285;

    // 0x142181205: mov r10, rdx
    r10 = v19285;

    // 0x142181208: xor rbx, r8
    rbx = t393;

    // 0x14218120b: imul rbx, r8
    rbx = t394;

    // 0x14218120f: mov rcx, rbx
    rcx = v19338;

    // 0x142181212: shr rcx, 0x3c
    rcx = t395;

    // 0x142181216: mov rdx, rbx
    rdx = v19338;

    // 0x142181219: shr rdx, 0x20
    rdx = t396;

    // 0x14218121d: shr rdx, cl
    rdx = t397;

    // 0x142181220: xor rsi, r11
    rsi = t398;

    // 0x142181223: imul rsi, r9
    rsi = t399;

    // 0x142181227: xor rdx, rbx
    rdx = t400;

    // 0x14218122a: imul rdx, r8
    rdx = t401;

    // 0x14218122e: xor rsi, rdx
    rsi = t402;

    // 0x14218123b: xor r11, rsi
    r11 = t403;

    // 0x142181248: mov r8, r10
    r8 = v19329;

    // 0x14218124b: xor r8, rsi
    r8 = t404;

    // 0x14218124e: imul r8, rsi
    r8 = t405;

    // 0x142181252: mov rcx, r8
    rcx = v19416;

    // 0x142181255: shr rcx, 0x3c
    rcx = t406;

    // 0x142181259: mov rbx, r8
    rbx = v19416;

    // 0x14218125c: shr rbx, 0x20
    rbx = t407;

    // 0x142181260: shr rbx, cl
    rbx = t408;

    // 0x142181263: xor rbx, r8
    rbx = t409;

    // 0x142181266: imul rbx, rsi
    rbx = t410;

    // 0x14218126a: xor rbx, rdx
    rbx = t411;

    // 0x142181277: xor r9, rbx
    r9 = t412;

    // 0x142181284: mov r8, r10
    r8 = v19329;

    // 0x142181287: xor r8, rsi
    r8 = t413;

    // 0x14218128a: imul r8, rsi
    r8 = t414;

    // 0x14218128e: mov rcx, r8
    rcx = v19483;

    // 0x142181291: shr rcx, 0x3c
    rcx = t415;

    // 0x142181295: mov rbx, r8
    rbx = v19483;

    // 0x142181298: shr rbx, 0x20
    rbx = t416;

    // 0x14218129c: shr rbx, cl
    rbx = t417;

    // 0x14218129f: or r9, r11
    r9 = t418;

    // 0x1421812a2: xor rbx, r8
    rbx = t419;

    // 0x1421812a5: imul rbx, rsi
    rbx = t420;

    // 0x1421812a9: xor rbx, rdx
    rbx = t421;

    // 0x1421812b6: xor rcx, rbx
    rcx = t422;

    // 0x1421812c2: mov r8, qword ptr [rbp - 0x18]
    r8 = v18047;

    // 0x1421812ca: mov r13, qword ptr [rbp - 0x98]
    r13 = v12481;

    // 0x1421812da: mov rsi, qword ptr [rbp - 0x10]
    rsi = v14072;

    // 0x1421812de: lea rbx, [rsi + r8]
    rbx = v19585;

    // 0x1421812e2: mov r14, r8
    r14 = v19568;

    // 0x1421812f3: sub r15, rbx
    r15 = t423;

    // 0x1421812f6: neg rbx
    rbx = t424;

    // 0x142181300: imul r15, rax
    r15 = v19604;

    // 0x142181306: or rcx, r9
    rcx = t425;

    // 0x142181309: sete al
    rax = t426;

    // 0x14218130c: mov r11, rax
    r11 = v19651;

    // 0x14218131d: mov r8, r10
    r8 = v19329;

    // 0x142181320: xor r8, rax
    r8 = t427;

    // 0x142181323: imul r8, rax
    r8 = t428;

    // 0x142181327: mov rcx, r8
    rcx = v19677;

    // 0x14218132a: shr rcx, 0x3c
    rcx = t429;

    // 0x14218132e: mov r9, r8
    r9 = v19677;

    // 0x142181331: shr r9, 0x20
    r9 = t430;

    // 0x142181335: shr r9, cl
    r9 = t431;

    // 0x142181338: xor r9, r8
    r9 = t432;

    // 0x14218133b: imul r9, rax
    r9 = t433;

    // 0x14218133f: xor r9, rdx
    r9 = t434;

    // 0x142181349: mov rax, r9
    rax = v19717;

    // 0x14218134c: sub rax, rsi
    rax = t435;

    // 0x14218134f: sub rax, r14
    rax = v19737;

    // 0x142181352: sub rax, r15
    rax = t436;

    // 0x14218135f: add rdx, rax
    rdx = t437;

    // 0x142181362: mov eax, r11d
    rax = t438;

    // 0x142181365: and eax, edi
    rax = t439;

    // 0x142181367: imul rdx, rax
    rdx = t440;

    // 0x14218136b: mov rdi, rax
    rdi = v19775;

    // 0x14218136e: lea r9, [r15 + rdx]
    r9 = t441;

    // 0x142181372: sub rbx, r9
    rbx = t442;

    // 0x14218137f: add r11, rbx
    r11 = t443;

    // 0x14218138c: mov r10, qword ptr [rbp - 0x100]
    r10 = v12729;

    // 0x142181393: mov r12, r10
    r12 = v19810;

    // 0x14218139d: mov rcx, r12
    rcx = v19821;

    // 0x1421813a4: mov rax, r12
    rax = v19821;

    // 0x1421813b8: mov r14, r10
    r14 = v19810;

    // 0x1421813c2: mov rcx, r14
    rcx = v19861;

    // 0x1421813c9: mov rbx, r14
    rbx = v19861;

    // 0x1421813fb: mov r8, r10
    r8 = v19810;

    // 0x142181405: mov rcx, r8
    rcx = v19939;

    // 0x14218140c: mov r14, r8
    r14 = v19939;

    // 0x142181437: mov r8, r10
    r8 = v19810;

    // 0x142181441: mov rcx, r8
    rcx = v20006;

    // 0x142181448: mov r14, r8
    r14 = v20006;

    // 0x14218146c: mov r12, qword ptr [rbp - 0x78]
    r12 = v13417;

    // 0x14218147a: imul r11, r8
    r11 = v19800;

    // 0x14218147e: mov rsi, r8
    rsi = v20080;

    // 0x1421814a0: mov rcx, r10
    rcx = v20124;

    // 0x1421814a7: mov r8, r10
    r8 = v20124;

    // 0x1421814bb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v14072;

    // 0x1421814bf: sub r8, rcx
    r8 = t444;

    // 0x1421814c2: mov r10, qword ptr [rbp - 0x18]
    r10 = v19568;

    // 0x1421814c6: sub r8, r10
    r8 = v20173;

    // 0x1421814c9: sub r8, r15
    r8 = t445;

    // 0x1421814cc: sub r8, rdx
    r8 = t446;

    // 0x1421814cf: sub r8, r11
    r8 = t447;

    // 0x1421814dc: add rax, r8
    rax = t448;

    // 0x1421814df: add rcx, qword ptr [rbp - 0x1e8]
    rcx = t449;

    // 0x1421814e6: add rcx, r10
    rcx = v20225;

    // 0x1421814e9: add rcx, r9
    rcx = t450;

    // 0x1421814ec: add rcx, r11
    rcx = t451;

    // 0x1421814ef: mov rdx, rcx
    rdx = v20249;

    // 0x1421814fc: add rcx, rdx
    rcx = t452;

    // 0x14218150d: add rcx, rax
    rcx = v20261;

    // 0x142181517: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v13987;

    // 0x14218151e: or rcx, qword ptr [rbp - 0xa8]
    rcx = t453;

    // 0x142181525: mov rax, qword ptr [rbp - 0x58]
    rax = v13787;

    // 0x142181529: or rax, rcx
    rax = t454;

    // 0x14218152c: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v17824;

    // 0x14218153c: mov r8, rcx
    r8 = v20339;

    // 0x14218153f: mov rcx, qword ptr [rbp - 0x148]
    rcx = v14040;

    // 0x14218154d: or rcx, rdx
    rcx = v20358;

    // 0x142181558: or rax, rdi
    rax = t455;

    // 0x14218155b: or rax, rcx
    rax = t456;

    // 0x14218155e: or rax, qword ptr [rbp - 0x28]
    rax = v20401;

    // 0x142181570: imul rdx, rax
    rdx = t457;

    // 0x142181582: mov r9, rax
    r9 = v20432;

    // 0x142181585: xor r9, rsi
    r9 = v20434;

    // 0x14218158c: mov rcx, r9
    rcx = v20445;

    // 0x142181593: mov r8, r9
    r8 = v20445;

    // 0x1421815a7: add rcx, rdx
    rcx = t458;

    // 0x1421815aa: imul rcx, qword ptr [rbp - 0xf0]
    rcx = t459;

    // 0x1421815ca: mov r9, rax
    r9 = v20432;

    // 0x1421815cd: xor r9, rsi
    r9 = v20510;

    // 0x1421815d4: mov rcx, r9
    rcx = v20521;

    // 0x1421815db: mov rdx, r9
    rdx = v20521;

    // 0x1421815f9: mov r10, rax
    r10 = v20432;

    // 0x1421815fc: xor r10, r9
    r10 = v20568;

    // 0x142181603: mov rcx, r10
    rcx = v20579;

    // 0x14218160a: mov rsi, r10
    rsi = v20579;

    // 0x142181635: xor rax, r8
    rax = v20635;

    // 0x14218163c: mov rcx, rax
    rcx = v20644;

    // 0x142181643: mov r9, rax
    r9 = v20644;

    // 0x14218165a: or rcx, r11
    rcx = v20610;

    // 0x142181674: or rax, rcx
    rax = v20682;

    // 0x142181696: mov r9, rdx
    r9 = v20742;

    // 0x1421816a0: mov rcx, r9
    rcx = v20755;

    // 0x1421816a7: mov rsi, r9
    rsi = v20755;

    // 0x1421816c2: mov r10, rdx
    r10 = v20742;

    // 0x1421816cc: mov rcx, r10
    rcx = v20806;

    // 0x1421816d3: mov r8, r10
    r8 = v20806;

    // 0x1421816fe: mov r10, rdx
    r10 = v20742;

    // 0x142181708: mov rcx, r10
    rcx = v20873;

    // 0x14218170f: mov r11, r10
    r11 = v20873;

    // 0x142181741: mov rcx, rdx
    rcx = v20938;

    // 0x142181748: mov r11, rdx
    r11 = v20938;

    // 0x142181783: mov rdi, qword ptr [rbp - 0x220]
    rdi = v15964;

    // 0x14218178a: mov r8, rdi
    r8 = v21034;

    // 0x142181794: mov rcx, r8
    rcx = v21045;

    // 0x14218179b: mov rdx, r8
    rdx = v21045;

    // 0x1421817bd: mov rsi, rdi
    rsi = v21034;

    // 0x1421817c7: mov rcx, rsi
    rcx = v21106;

    // 0x1421817ce: mov r8, rsi
    r8 = v21106;

    // 0x1421817f9: mov r8, rdi
    r8 = v21034;

    // 0x142181803: mov rcx, r8
    rcx = v21173;

    // 0x14218180a: mov r10, r8
    r10 = v21173;

    // 0x14218183c: mov rcx, rdi
    rcx = v21238;

    // 0x142181843: mov r10, rdi
    r10 = v21238;

    // 0x14218187d: mov rax, qword ptr [rbp - 0x210]
    rax = v17466;

    // 0x14218189a: mov r8, rax
    r8 = v21358;

    // 0x14218189d: xor r8, rsi
    r8 = v21360;

    // 0x1421818a4: mov rcx, r8
    rcx = v21371;

    // 0x1421818ab: mov rdx, r8
    rdx = v21371;

    // 0x1421818c2: mov r11, rax
    r11 = v21358;

    // 0x1421818c5: xor r11, r10
    r11 = v21407;

    // 0x1421818cc: mov rcx, r11
    rcx = v21418;

    // 0x1421818d3: mov r8, r11
    r8 = v21418;

    // 0x1421818f5: mov r10, rax
    r10 = v21358;

    // 0x1421818f8: xor r10, rsi
    r10 = v21469;

    // 0x1421818ff: mov rcx, r10
    rcx = v21480;

    // 0x142181906: mov r11, r10
    r11 = v21480;

    // 0x142181934: or rsi, rcx
    rsi = v21511;

    // 0x142181941: xor rax, r8
    rax = v21552;

    // 0x142181948: mov rcx, rax
    rcx = v21561;

    // 0x14218194f: mov r10, rax
    r10 = v21561;

    // 0x142181972: or rax, rsi
    rax = v21545;

    // 0x1421819c6: mov rax, r10
    rax = v21711;

    // 0x1421819cc: mov r15, rax
    r15 = v21722;

    // 0x142181a03: mov rax, r10
    rax = v21711;

    // 0x142181a09: mov r10, rax
    r10 = v21769;

    // 0x142181a0c: mov rbx, rdi
    rbx = v21763;

    // 0x142181a1c: mov r12, rax
    r12 = v21769;

    // 0x142181a1f: mov r9, qword ptr [rbp - 0xe0]
    r9 = v12716;

    // 0x142181a26: add r12, r9
    r12 = v21805;

    // 0x142181a29: mov r11, qword ptr [rbp - 0x158]
    r11 = v12703;

    // 0x142181a30: adc rbx, r11
    rbx = v21786;

    // 0x142181a33: mov rdi, qword ptr [rbp - 0x48]
    rdi = v19651;

    // 0x142181a37: or edi, r13d
    rdi = t460;

    // 0x142181a3a: and edi, dword ptr [rbp - 0x70]
    rdi = t461;

    // 0x142181a51: mov rax, qword ptr [rbp - 0x200]
    rax = v18302;

    // 0x142181a58: or rax, qword ptr [rbp - 0x208]
    rax = t462;

    // 0x142181a5f: sete dl
    rdx = t463;

    // 0x142181a62: mov eax, dword ptr [rbp - 0x184]
    rax = t464;

    // 0x142181a68: and eax, edx
    rax = t465;

    // 0x142181a6c: or edx, eax
    rdx = t465;

    // 0x142181a74: or esi, edx
    rsi = t466;

    // 0x142181a82: or eax, esi
    rax = t467;

    // 0x142181a8a: or edx, eax
    rdx = t468;

    // 0x142181a92: or eax, edx
    rax = t469;

    // 0x142181aa0: or edx, eax
    rdx = t470;

    // 0x142181aa2: mov eax, edx
    rax = t470;

    // 0x142181aa4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v18812;

    // 0x142181aae: or edx, eax
    rdx = t471;

    // 0x142181ab3: and edx, eax
    rdx = t472;

    // 0x142181ab5: and edx, 1
    rdx = t473;

    // 0x142181ab8: or edx, edi
    rdx = t474;

    // 0x142181abe: imul rbx, rdx
    rbx = t475;

    // 0x142181ac2: imul r12, rdx
    r12 = t476;

    // 0x142181ac6: add r15, r12
    r15 = t477;

    // 0x142181ac9: adc r8, rbx
    r8 = t478;

    // 0x142181aeb: mov rax, r9
    rax = v21807;

    // 0x142181af1: add rdx, rsi
    rdx = v22067;

    // 0x142181af4: mov rcx, r11
    rcx = v21817;

    // 0x142181afb: add rcx, rdx
    rcx = v22080;

    // 0x142181afe: add rax, r10
    rax = v21774;

    // 0x142181b01: adc rcx, qword ptr [rbp - 0xa0]
    rcx = v21786;

    // 0x142181b08: sub rax, r12
    rax = t479;

    // 0x142181b0b: sbb rcx, rbx
    rcx = t480;

    // 0x142181b12: imul rcx, r14
    rcx = v22126;

    // 0x142181b16: imul rax, r14
    rax = v22118;

    // 0x142181b1a: add rax, r15
    rax = t481;

    // 0x142181b21: adc rcx, r8
    rcx = t482;

    // 0x142181b35: imul rax, qword ptr [rbp - 0x58]
    rax = t483;

    // 0x142181b44: add rcx, rax
    rcx = t484;

    // 0x142181b47: imul rcx, qword ptr [rbp - 0x60]
    rcx = t485;

    // 0x142181b5a: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v12755;

    // 0x142181b61: imul rax, rdi
    rax = t486;

    // 0x142181b65: mov rsi, qword ptr [rbp - 0x150]
    rsi = v14005;

    // 0x142181b6c: mov rcx, rsi
    rcx = v22230;

    // 0x142181b6f: imul rcx, rdi
    rcx = t487;

    // 0x142181b7d: imul rdx, rcx
    rdx = t488;

    // 0x142181b81: add rdx, rax
    rdx = t489;

    // 0x142181b8e: imul rax, rdi
    rax = t490;

    // 0x142181b9c: imul rdi, rcx
    rdi = t491;

    // 0x142181ba0: add rdi, rax
    rdi = t492;

    // 0x142181ba3: mov rax, qword ptr [rbp - 0x10]
    rax = v20365;

    // 0x142181ba7: or rax, qword ptr [rbp - 0x20]
    rax = t493;

    // 0x142181bab: or rax, qword ptr [rbp - 0x28]
    rax = v22274;

    // 0x142181baf: imul rdi, rax
    rdi = t494;

    // 0x142181bb3: mov r8, rax
    r8 = v22281;

    // 0x142181bba: add rdi, rdx
    rdi = t495;

    // 0x142181bce: mov rdx, qword ptr [rbp - 0x90]
    rdx = v12781;

    // 0x142181bd5: imul rax, rdx
    rax = t496;

    // 0x142181bd9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v13179;

    // 0x142181be0: sub rax, rcx
    rax = t497;

    // 0x142181be3: imul rax, rsi
    rax = t498;

    // 0x142181be7: sub rdx, rcx
    rdx = t499;

    // 0x142181bea: add rcx, rax
    rcx = t500;

    // 0x142181bed: sub rdx, rax
    rdx = t501;

    // 0x142181bf0: imul rdx, r8
    rdx = t502;

    // 0x142181bf4: add rdx, rcx
    rdx = t503;

    // 0x142181bfe: mov rax, rsi
    rax = v22230;

    // 0x142181c01: mov rdi, qword ptr [rbp - 0x80]
    rdi = v12794;

    // 0x142181c05: imul rax, rdi
    rax = t504;

    // 0x142181c13: imul r8, rax
    r8 = t505;

    // 0x142181c21: imul r9, rax
    r9 = t506;

    // 0x142181c3f: mov rax, r9
    rax = v22409;

    // 0x142181c42: sub rax, rdi
    rax = t507;

    // 0x142181c45: add rsi, rax
    rsi = t508;

    // 0x142181c48: mov rax, qword ptr [rbp - 0x228]
    rax = v15209;

    // 0x142181c65: mov r11, rax
    r11 = v22467;

    // 0x142181c68: xor r11, r10
    r11 = v22469;

    // 0x142181c6f: mov rcx, r11
    rcx = v22480;

    // 0x142181c76: mov rdx, r11
    rdx = v22480;

    // 0x142181c8d: mov r14, rax
    r14 = v22467;

    // 0x142181c90: xor r14, rbx
    r14 = v22516;

    // 0x142181c97: mov rcx, r14
    rcx = v22527;

    // 0x142181c9e: mov r11, r14
    r11 = v22527;

    // 0x142181cc0: mov rbx, rax
    rbx = v22467;

    // 0x142181cc3: xor rbx, r10
    rbx = v22578;

    // 0x142181cca: mov rcx, rbx
    rcx = v22589;

    // 0x142181cd1: mov r14, rbx
    r14 = v22589;

    // 0x142181cff: or r10, rcx
    r10 = v22620;

    // 0x142181d0c: xor rax, r11
    rax = v22661;

    // 0x142181d13: mov rcx, rax
    rcx = v22670;

    // 0x142181d1a: mov rbx, rax
    rbx = v22670;

    // 0x142181d3b: add r8, rdi
    r8 = t509;

    // 0x142181d3e: imul rsi, qword ptr [rbp - 0x148]
    rsi = v22442;

    // 0x142181d4d: add r8, rsi
    r8 = t510;

    // 0x142181d56: add bl, 8
    rbx = 0xfdb0eb2b;

    // 0x142181d5b: or rax, r10
    rax = v22654;

    // 0x142181d61: mov esi, ecx
    rsi = 0x1;

    // 0x142181d69: mov rax, qword ptr [rbp - 0x230]
    rax = v15610;

    // 0x142181d86: mov r14, rax
    r14 = v22816;

    // 0x142181d89: xor r14, r11
    r14 = v22818;

    // 0x142181d90: mov rcx, r14
    rcx = v22829;

    // 0x142181d97: mov r10, r14
    r10 = v22829;

    // 0x142181dab: mov r12, rax
    r12 = v22816;

    // 0x142181dae: xor r12, r15
    r12 = v22858;

    // 0x142181db1: imul r12, r15
    r12 = 0x7b5ce814216203e9;

    // 0x142181db5: mov rcx, r12
    rcx = v22869;

    // 0x142181dbc: mov rdx, r12
    rdx = v22869;

    // 0x142181dee: mov r14, rax
    r14 = v22816;

    // 0x142181df1: xor r14, r10
    r14 = v22936;

    // 0x142181df8: mov rcx, r14
    rcx = v22947;

    // 0x142181dff: mov r15, r14
    r15 = v22947;

    // 0x142181e20: or r10, r11
    r10 = v22929;

    // 0x142181e2d: xor rax, r11
    rax = v23010;

    // 0x142181e34: mov rcx, rax
    rcx = v23019;

    // 0x142181e3b: mov r14, rax
    r14 = v23019;

    // 0x142181e5e: or rax, r10
    rax = v23003;

    // 0x142181e64: mov rdi, rcx
    rdi = v23089;

    // 0x142181e8a: mov rdx, rax
    rdx = v23121;

    // 0x142181e8d: xor rdx, r11
    rdx = v23123;

    // 0x142181e94: mov rcx, rdx
    rcx = v23134;

    // 0x142181e9b: mov r10, rdx
    r10 = v23134;

    // 0x142181eb2: mov r15, rax
    r15 = v23121;

    // 0x142181eb5: xor r15, r14
    r15 = v23170;

    // 0x142181ebc: mov rcx, r15
    rcx = v23181;

    // 0x142181ec3: mov rdx, r15
    rdx = v23181;

    // 0x142181ed4: imul rdx, r14
    rdx = 0xcadb59d0193383bd;

    // 0x142181ee5: mov r14, rax
    r14 = v23121;

    // 0x142181ee8: xor r14, r11
    r14 = v23232;

    // 0x142181eef: mov rcx, r14
    rcx = v23243;

    // 0x142181ef6: mov r15, r14
    r15 = v23243;

    // 0x142181f14: xor r15, rdx
    r15 = 0x5f6b8511d9cda3ba;

    // 0x142181f24: or r11, rcx
    r11 = v23274;

    // 0x142181f31: xor rax, r10
    rax = v23315;

    // 0x142181f38: mov rcx, rax
    rcx = v23324;

    // 0x142181f3f: mov r14, rax
    r14 = v23324;

    // 0x142181f50: xor r14, rdx
    r14 = 0x5dd247b4cbba4c92;

    // 0x142181f64: or r10b, sil
    r10 = 0x3;

    // 0x142181f67: xor ecx, ecx
    rcx = 0x0;

    // 0x142181f69: or rax, r11
    rax = v23308;

    // 0x1403ce119: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xe1;
    *(uint64_t*)0x7fff001fee38 = 0x1403ce11e;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t511;
    *(uint8_t*)0x7fff001fee4e = t512;
    *(uint8_t*)0x7fff001fee4d = t513;
    *(uint8_t*)0x7fff001fee4c = t514;
    *(uint8_t*)0x7fff001fee4b = t515;
    *(uint8_t*)0x7fff001fee4a = t516;
    *(uint8_t*)0x7fff001fee49 = t517;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t518;
    *(uint8_t*)0x7fff001fee76 = t519;
    *(uint8_t*)0x7fff001fee75 = t520;
    *(uint8_t*)0x7fff001fee74 = t521;
    *(uint8_t*)0x7fff001fee73 = t522;
    *(uint8_t*)0x7fff001fee72 = t523;
    *(uint8_t*)0x7fff001fee71 = t524;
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
    *(uint8_t*)0x7fff001fee97 = t525;
    *(uint8_t*)0x7fff001fee96 = t526;
    *(uint8_t*)0x7fff001fee95 = t527;
    *(uint8_t*)0x7fff001fee94 = t528;
    *(uint8_t*)0x7fff001fee93 = t529;
    *(uint8_t*)0x7fff001fee92 = t530;
    *(uint8_t*)0x7fff001fee91 = t531;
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
    *(uint8_t*)0x7fff001feecf = t532;
    *(uint8_t*)0x7fff001feece = t533;
    *(uint8_t*)0x7fff001feecd = t534;
    *(uint8_t*)0x7fff001feecc = t535;
    *(uint8_t*)0x7fff001feecb = t536;
    *(uint8_t*)0x7fff001feeca = t537;
    *(uint8_t*)0x7fff001feec9 = t538;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t539;
    *(uint8_t*)0x7fff001fee26 = t540;
    *(uint8_t*)0x7fff001fee25 = t541;
    *(uint8_t*)0x7fff001fee24 = t542;
    *(uint8_t*)0x7fff001fee23 = t543;
    *(uint8_t*)0x7fff001fee22 = t544;
    *(uint8_t*)0x7fff001fee21 = t545;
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
    *(uint8_t*)0x7fff001fef2f = t546;
    *(uint8_t*)0x7fff001fef2e = t547;
    *(uint8_t*)0x7fff001fef2d = t548;
    *(uint8_t*)0x7fff001fef2c = t549;
    *(uint8_t*)0x7fff001fef2b = t550;
    *(uint8_t*)0x7fff001fef2a = t551;
    *(uint8_t*)0x7fff001fef29 = t552;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t553;
    *(uint8_t*)0x7fff001fef3e = t554;
    *(uint8_t*)0x7fff001fef3d = t555;
    *(uint8_t*)0x7fff001fef3c = t556;
    *(uint8_t*)0x7fff001fef3b = t557;
    *(uint8_t*)0x7fff001fef3a = t558;
    *(uint8_t*)0x7fff001fef39 = t559;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t560;
    *(uint8_t*)0x7fff001fef46 = t561;
    *(uint8_t*)0x7fff001fef45 = t562;
    *(uint8_t*)0x7fff001fef44 = t563;
    *(uint8_t*)0x7fff001fef43 = t564;
    *(uint8_t*)0x7fff001fef42 = t565;
    *(uint8_t*)0x7fff001fef41 = t566;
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
    *(uint8_t*)0x7fff001fef67 = t567;
    *(uint8_t*)0x7fff001fef66 = t568;
    *(uint8_t*)0x7fff001fef65 = t569;
    *(uint8_t*)0x7fff001fef64 = t570;
    *(uint8_t*)0x7fff001fef63 = t571;
    *(uint8_t*)0x7fff001fef62 = t572;
    *(uint8_t*)0x7fff001fef61 = t573;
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
    *(uint8_t*)0x7fff001fef97 = t574;
    *(uint8_t*)0x7fff001fef96 = t575;
    *(uint8_t*)0x7fff001fef95 = t576;
    *(uint8_t*)0x7fff001fef94 = t577;
    *(uint8_t*)0x7fff001fef93 = t578;
    *(uint8_t*)0x7fff001fef92 = t579;
    *(uint8_t*)0x7fff001fef91 = t580;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t581;
    *(uint8_t*)0x7fff001fef9e = t582;
    *(uint8_t*)0x7fff001fef9d = t583;
    *(uint8_t*)0x7fff001fef9c = t584;
    *(uint8_t*)0x7fff001fef9b = t585;
    *(uint8_t*)0x7fff001fef9a = t586;
    *(uint8_t*)0x7fff001fef99 = t587;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t588;
    *(uint8_t*)0x7fff001fefb6 = t589;
    *(uint8_t*)0x7fff001fefb5 = t590;
    *(uint8_t*)0x7fff001fefb4 = t591;
    *(uint8_t*)0x7fff001fefb3 = t592;
    *(uint8_t*)0x7fff001fefb2 = t593;
    *(uint8_t*)0x7fff001fefb1 = t594;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403ce128: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141111207: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141111218: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14099263e: push rbp
    *(uint8_t*)0x7fff001fee37 = t567;
    *(uint8_t*)0x7fff001fee36 = t568;
    *(uint8_t*)0x7fff001fee35 = t569;
    *(uint8_t*)0x7fff001fee34 = t570;
    *(uint8_t*)0x7fff001fee33 = t571;
    *(uint8_t*)0x7fff001fee32 = t572;
    *(uint8_t*)0x7fff001fee31 = t573;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140992665: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7ba256ce51a0d2b;

    // 0x14099266b: mov qword ptr [rbp - 0x1e8], rcx
    *(uint64_t*)0x7fff001fec48 = v2813;

    // 0x14099267e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7ba256ce51a0d2c;

    // 0x140992684: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2843;

    // 0x1409926a7: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x14099275e: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v3019;

    // 0x14099278e: mov dword ptr [rbp - 0x108], edi
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x1409927cf: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409927d6: mov dword ptr [rbp - 0x100], esi
    *(uint32_t*)0x7fff001fed30 = 0x1;

    // 0x140992865: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3366;

    // 0x140992889: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3342;

    // 0x1409928a0: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3309;

    // 0x1409928b1: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3262;

    // 0x1409928e5: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x140992914: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3587;

    // 0x140992927: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140992945: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v3652;

    // 0x140992950: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x20;

    // 0x140992969: mov qword ptr [rbp - 0x1f0], rax
    *(uint64_t*)0x7fff001fec40 = v3722;

    // 0x140992970: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140992993: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x140992997: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbe33a1f872d4677b;

    // 0x14099299a: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1409929aa: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbe33a1f872d4677c;

    // 0x1409929b0: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3821;

    // 0x1409929d1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x956b59575a6a123d;

    // 0x1409929d7: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3873;

    // 0x1409929ea: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x956b59575a6a123e;

    // 0x1409929f0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3903;

    // 0x140992a26: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v2856;

    // 0x140992a92: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140992a99: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140992aa7: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v3955;

    // 0x140992ad3: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v4066;

    // 0x140992ae6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140992afa: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v4194;

    // 0x140992b05: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t595;
    *(uint8_t*)0x7fff001feda6 = t596;
    *(uint8_t*)0x7fff001feda5 = t597;
    *(uint8_t*)0x7fff001feda4 = t598;
    *(uint8_t*)0x7fff001feda3 = t599;
    *(uint8_t*)0x7fff001feda2 = t600;
    *(uint8_t*)0x7fff001feda1 = t601;
    *(uint64_t*)0x7fff001feda0 = v4207;

    // 0x140992b10: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v4220;

    // 0x140992b1b: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v4233;

    // 0x140992b26: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t602;
    *(uint8_t*)0x7fff001feca6 = t603;
    *(uint8_t*)0x7fff001feca5 = t604;
    *(uint8_t*)0x7fff001feca4 = t605;
    *(uint8_t*)0x7fff001feca3 = t606;
    *(uint8_t*)0x7fff001feca2 = t607;
    *(uint8_t*)0x7fff001feca1 = t608;
    *(uint64_t*)0x7fff001feca0 = v4246;

    // 0x140992b31: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v4259;

    // 0x140992b3c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t609;
    *(uint8_t*)0x7fff001fedae = t610;
    *(uint8_t*)0x7fff001fedad = t611;
    *(uint8_t*)0x7fff001fedac = t612;
    *(uint8_t*)0x7fff001fedab = t613;
    *(uint8_t*)0x7fff001fedaa = t614;
    *(uint8_t*)0x7fff001feda9 = t615;
    *(uint64_t*)0x7fff001feda8 = v4272;

    // 0x140992b4a: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t616;
    *(uint8_t*)0x7fff001fec9e = t617;
    *(uint8_t*)0x7fff001fec9d = t618;
    *(uint8_t*)0x7fff001fec9c = t619;
    *(uint8_t*)0x7fff001fec9b = t620;
    *(uint8_t*)0x7fff001fec9a = t621;
    *(uint8_t*)0x7fff001fec99 = t622;
    *(uint64_t*)0x7fff001fec98 = v4285;

    // 0x140992b58: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v4298;

    // 0x140992b66: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t623;
    *(uint8_t*)0x7fff001fec86 = t624;
    *(uint8_t*)0x7fff001fec85 = t625;
    *(uint8_t*)0x7fff001fec84 = t626;
    *(uint8_t*)0x7fff001fec83 = t627;
    *(uint8_t*)0x7fff001fec82 = t628;
    *(uint8_t*)0x7fff001fec81 = t629;
    *(uint64_t*)0x7fff001fec80 = v4311;

    // 0x140992b74: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v4324;

    // 0x140992b82: mov qword ptr [rbp - 0x1c0], rcx
    *(uint64_t*)0x7fff001fec70 = v4337;

    // 0x140992b90: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t630;
    *(uint8_t*)0x7fff001fec6e = t631;
    *(uint8_t*)0x7fff001fec6d = t632;
    *(uint8_t*)0x7fff001fec6c = t633;
    *(uint8_t*)0x7fff001fec6b = t634;
    *(uint8_t*)0x7fff001fec6a = t635;
    *(uint8_t*)0x7fff001fec69 = t636;
    *(uint64_t*)0x7fff001fec68 = v4350;

    // 0x140992b9e: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t637;
    *(uint8_t*)0x7fff001fec66 = t638;
    *(uint8_t*)0x7fff001fec65 = t639;
    *(uint8_t*)0x7fff001fec64 = t640;
    *(uint8_t*)0x7fff001fec63 = t641;
    *(uint8_t*)0x7fff001fec62 = t642;
    *(uint8_t*)0x7fff001fec61 = t643;
    *(uint64_t*)0x7fff001fec60 = v4363;

    // 0x140992bac: mov qword ptr [rbp - 0x1e0], rcx
    *(uint64_t*)0x7fff001fec50 = v4376;

    // 0x140992bba: mov qword ptr [rbp - 0x1d8], rcx
    *(uint64_t*)0x7fff001fec58 = v4389;

    // 0x140992bc8: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t644;
    *(uint8_t*)0x7fff001fecee = t645;
    *(uint8_t*)0x7fff001feced = t646;
    *(uint8_t*)0x7fff001fecec = t647;
    *(uint8_t*)0x7fff001feceb = t648;
    *(uint8_t*)0x7fff001fecea = t649;
    *(uint8_t*)0x7fff001fece9 = t650;
    *(uint64_t*)0x7fff001fece8 = v4402;

    // 0x140992bd6: mov qword ptr [rbp - 0x200], rcx
    *(uint64_t*)0x7fff001fec30 = v4415;

    // 0x140992be4: mov qword ptr [rbp - 0x1f8], rcx
    *(uint64_t*)0x7fff001fec38 = v4428;

    // 0x140992c06: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4483;

    // 0x140992c32: movups xmmword ptr [rbx + r14], xmm0
    *(uint128_t*)0x7fff001fec20 = 0x0;

    // 0x140992c3e: mov dword ptr [rcx + r14], edi
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x140992c5c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140992c5f: mov qword ptr [r12 + r14], r15
    *(uint64_t*)0x7fff001fec20 = v2856;

    // 0x140992c6b: mov dword ptr [rbp - 0x124], ecx
    *(uint32_t*)0x7fff001fed0c = 0x1;

    // 0x140992c76: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4629;

    // 0x140992d15: cmp esi, eax
    *(bytes<0>*)<sym> = 0x48;

    // 0x140992d2d: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140992d49: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4896;

    // 0x140992db5: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4920;

    // 0x140992de8: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v5014;

    // 0x140992e43: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140992e50: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5221;

    // 0x140992e58: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5239;

    // 0x140992f74: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v5555;

    // 0x140992fc1: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v5644;

    // 0x140992fd0: mov qword ptr [rbp - 0xd8], r13
    *(uint64_t*)0x7fff001fed58 = v5661;

    // 0x140992fdb: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v5676;

    // 0x140992ff4: mov dword ptr [rbp - 0xe8], edx
    *(uint32_t*)0x7fff001fed48 = 0xf85b0034;

    // 0x140992ffe: mov qword ptr [rbp - 0x1a0], rsi
    *(uint64_t*)0x7fff001fec90 = v5717;

    // 0x140993063: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14099306b: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409930ba: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409930c4: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409930dc: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409930eb: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14099313a: mov qword ptr [rbp - 0x168], r13
    *(uint64_t*)0x7fff001fecc8 = v6137;

    // 0x14099319a: mov qword ptr [rbp - 0x188], r8
    *(uint64_t*)0x7fff001feca8 = v6277;

    // 0x1409932e0: and edi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t651;

    // 0x1409932e6: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t652;
    *(uint8_t*)0x7fff001fedd6 = t653;
    *(uint8_t*)0x7fff001fedd5 = t654;
    *(uint8_t*)0x7fff001fedd4 = t655;
    *(uint8_t*)0x7fff001fedd3 = t656;
    *(uint8_t*)0x7fff001fedd2 = t657;
    *(uint8_t*)0x7fff001fedd1 = t658;
    *(uint64_t*)0x7fff001fedd0 = v6648;

    // 0x1409933af: add qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v4194;

    // 0x1409933c0: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v6914;

    // 0x1409933d1: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v6889;

    // 0x1409933e5: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v6961;

    // 0x1409933f7: and ecx, r8d
    *(bytes<0>*)<sym> = t659;

    // 0x1409933fd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t660;
    *(uint8_t*)0x7fff001fedf6 = t661;
    *(uint8_t*)0x7fff001fedf5 = t662;
    *(uint8_t*)0x7fff001fedf4 = t663;
    *(uint8_t*)0x7fff001fedf3 = t664;
    *(uint8_t*)0x7fff001fedf2 = t665;
    *(uint8_t*)0x7fff001fedf1 = t666;
    *(uint64_t*)0x7fff001fedf0 = v6990;

    // 0x1409934ef: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7288;

    // 0x140993582: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7467;

    // 0x14099360b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7637;

    // 0x140993622: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc7ea029c5b8ce56c;

    // 0x140993628: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v7683;

    // 0x140993632: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140993686: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xfc;
    *(uint8_t*)0x7fff001fed66 = 0xf3;
    *(uint8_t*)0x7fff001fed65 = 0x4a;
    *(uint8_t*)0x7fff001fed64 = 0x5c;
    *(uint64_t*)0x7fff001fed60 = v7778;

    // 0x140993691: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1409936d1: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v7867;

    // 0x140993737: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v7977;

    // 0x140993755: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8031;

    // 0x14099378e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8107;

    // 0x140993799: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t667;
    *(uint8_t*)0x7fff001fedde = t668;
    *(uint8_t*)0x7fff001feddd = t669;
    *(uint8_t*)0x7fff001feddc = t670;
    *(uint8_t*)0x7fff001feddb = t671;
    *(uint8_t*)0x7fff001fedda = t672;
    *(uint8_t*)0x7fff001fedd9 = t673;
    *(uint64_t*)0x7fff001fedd8 = v8129;

    // 0x14099387d: imul r10d, dword ptr [rbp - 0x90], 0xa598f417
    *(bytes<0>*)<sym> = t674;

    // 0x140993893: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v8419;

    // 0x1409938a3: and edx, edi
    *(bytes<0>*)<sym> = t675;

    // 0x1409938a9: dec r11d
    *(bytes<0>*)<sym> = t676;

    // 0x1409938ac: and r11d, edi
    *(bytes<0>*)<sym> = t677;

    // 0x1409938b2: shr r9d, 0xf
    *(bytes<0>*)<sym> = t678;

    // 0x1409938b8: cmp ax, dx
    *(bytes<0>*)<sym> = t679;

    // 0x1409938be: lea r14d, [rcx + r9]
    *(bytes<0>*)<sym> = t680;

    // 0x1409938c5: and r15d, edi
    *(bytes<0>*)<sym> = t681;

    // 0x1409938cb: cmp dx, r11w
    *(bytes<0>*)<sym> = t682;

    // 0x1409938d3: lea edx, [r8 + rdi]
    *(bytes<0>*)<sym> = t683;

    // 0x1409938d7: add edx, r14d
    *(bytes<0>*)<sym> = t684;

    // 0x1409938dd: shl edx, 0xf
    *(bytes<0>*)<sym> = t685;

    // 0x1409938e0: or edx, r11d
    *(bytes<0>*)<sym> = t686;

    // 0x1409938e3: and r12d, edi
    *(bytes<0>*)<sym> = t687;

    // 0x1409938e9: shr r14d, 0x1e
    *(bytes<0>*)<sym> = t688;

    // 0x1409938ed: test r15d, r15d
    *(bytes<0>*)<sym> = v8494;

    // 0x1409938f7: cmp r15w, r12w
    *(bytes<0>*)<sym> = t689;

    // 0x14099390d: mov qword ptr [rsi + rax], rbx
    *(uint64_t*)0x7fff001fec20 = v8595;

    // 0x140993919: lea r15d, [r14 + rax]
    *(bytes<0>*)<sym> = t690;

    // 0x14099392a: movzx r8d, r15b
    *(bytes<0>*)<sym> = t691;
    *(bytes<0>*)<sym> = t692;

    // 0x14099392e: shl r8d, 0x1e
    *(bytes<0>*)<sym> = t693;

    // 0x140993937: and edx, eax
    *(bytes<0>*)<sym> = t694;

    // 0x140993961: or edx, r8d
    *(bytes<0>*)<sym> = t695;

    // 0x14099396e: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v8725;

    // 0x1409939a1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xf7;
    *(uint8_t*)0x7fff001fed5e = 0x85;
    *(uint8_t*)0x7fff001fed5d = 0x41;
    *(uint8_t*)0x7fff001fed5c = 0x52;
    *(uint64_t*)0x7fff001fed58 = v8789;

    // 0x1409939c6: lea r13d, [r8 + r10]
    *(bytes<0>*)<sym> = t696;

    // 0x1409939ca: add r13d, 0x2f6d0af1
    *(bytes<0>*)<sym> = t697;

    // 0x1409939dd: and r13d, edi
    *(bytes<0>*)<sym> = t698;

    // 0x1409939ef: cmp ax, r13w
    *(bytes<0>*)<sym> = t699;

    // 0x140993a0b: mov word ptr [r15 + rax], bx
    *(uint16_t*)0x7fff001fec20 = 0x34;

    // 0x140993a10: add r9d, r11d
    *(bytes<0>*)<sym> = t700;

    // 0x140993a13: add r10d, r9d
    *(bytes<0>*)<sym> = t701;

    // 0x140993a16: and edi, r10d
    *(bytes<0>*)<sym> = t702;

    // 0x140993a19: shl r10d, 0xf
    *(bytes<0>*)<sym> = t703;

    // 0x140993a1d: or r10d, r13d
    *(bytes<0>*)<sym> = t704;

    // 0x140993a27: cmp cx, di
    *(bytes<0>*)<sym> = t705;

    // 0x140993a2d: test r9d, 0x7fff
    *(bytes<0>*)<sym> = t706;

    // 0x140993a45: and r10d, eax
    *(bytes<0>*)<sym> = t707;

    // 0x140993a48: movzx eax, r11b
    *(bytes<0>*)<sym> = t708;
    *(bytes<0>*)<sym> = t709;

    // 0x140993a4c: shl eax, 0x1e
    *(bytes<0>*)<sym> = t710;

    // 0x140993a4f: or r10d, eax
    *(bytes<0>*)<sym> = t711;

    // 0x140993a93: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v9090;

    // 0x140993aa1: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v9113;

    // 0x140993b21: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t712;
    *(uint8_t*)0x7fff001feda6 = t713;
    *(uint8_t*)0x7fff001feda5 = t714;
    *(uint8_t*)0x7fff001feda4 = t715;
    *(uint8_t*)0x7fff001feda3 = t716;
    *(uint8_t*)0x7fff001feda2 = t717;
    *(uint8_t*)0x7fff001feda1 = t718;
    *(uint64_t*)0x7fff001feda0 = v9309;

    // 0x140993bab: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v9459;

    // 0x140993c61: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v9565;

    // 0x140993c70: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9681;

    // 0x140993c77: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v9700;

    // 0x140993d43: cmp rdi, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x140993d74: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v9962;

    // 0x140993dc0: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t719;
    *(uint8_t*)0x7fff001fed36 = t720;
    *(uint8_t*)0x7fff001fed35 = t721;
    *(uint8_t*)0x7fff001fed34 = t722;
    *(uint8_t*)0x7fff001fed33 = t723;
    *(uint8_t*)0x7fff001fed32 = t724;
    *(uint8_t*)0x7fff001fed31 = t725;
    *(uint64_t*)0x7fff001fed30 = v10110;

    // 0x140993e16: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t726;
    *(uint8_t*)0x7fff001fed8e = t727;
    *(uint8_t*)0x7fff001fed8d = t728;
    *(uint8_t*)0x7fff001fed8c = t729;
    *(uint8_t*)0x7fff001fed8b = t730;
    *(uint8_t*)0x7fff001fed8a = t731;
    *(uint8_t*)0x7fff001fed89 = t732;
    *(uint64_t*)0x7fff001fed88 = v10201;

    // 0x140993e5d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t733;
    *(uint8_t*)0x7fff001fed9e = t734;
    *(uint8_t*)0x7fff001fed9d = t735;
    *(uint8_t*)0x7fff001fed9c = t736;
    *(uint8_t*)0x7fff001fed9b = t737;
    *(uint8_t*)0x7fff001fed9a = t738;
    *(uint8_t*)0x7fff001fed99 = t739;
    *(uint64_t*)0x7fff001fed98 = v10260;

    // 0x140993ec9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t740;
    *(uint8_t*)0x7fff001fedae = t741;
    *(uint8_t*)0x7fff001fedad = t742;
    *(uint8_t*)0x7fff001fedac = t743;
    *(uint8_t*)0x7fff001fedab = t744;
    *(uint8_t*)0x7fff001fedaa = t745;
    *(uint8_t*)0x7fff001feda9 = t746;
    *(uint64_t*)0x7fff001feda8 = v10367;

    // 0x140993f83: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10593;

    // 0x140993faa: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v10624;

    // 0x140994010: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t747;
    *(uint8_t*)0x7fff001fedbe = t748;
    *(uint8_t*)0x7fff001fedbd = t749;
    *(uint8_t*)0x7fff001fedbc = t750;
    *(uint8_t*)0x7fff001fedbb = t751;
    *(uint8_t*)0x7fff001fedba = t752;
    *(uint8_t*)0x7fff001fedb9 = t753;
    *(uint64_t*)0x7fff001fedb8 = v10731;

    // 0x140994037: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t754;
    *(uint8_t*)0x7fff001fedc6 = t755;
    *(uint8_t*)0x7fff001fedc5 = t756;
    *(uint8_t*)0x7fff001fedc4 = t757;
    *(uint8_t*)0x7fff001fedc3 = t758;
    *(uint8_t*)0x7fff001fedc2 = t759;
    *(uint8_t*)0x7fff001fedc1 = t760;
    *(uint64_t*)0x7fff001fedc0 = v10766;

    // 0x140994141: mov qword ptr [rsi + rcx], rdi
    *(uint64_t*)0x7fff001fec20 = v11023;

    // 0x140994158: cmp ebx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140994174: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140994209: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140994230: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14099423e: mov qword ptr [r8], rdi
    *(uint8_t*)0x7fff001fee47 = t761;
    *(uint8_t*)0x7fff001fee46 = t762;
    *(uint8_t*)0x7fff001fee45 = t763;
    *(uint8_t*)0x7fff001fee44 = t764;
    *(uint8_t*)0x7fff001fee43 = t765;
    *(uint8_t*)0x7fff001fee42 = t766;
    *(uint8_t*)0x7fff001fee41 = t767;
    *(uint64_t*)0x7fff001fee40 = v11316;

    // 0x140994248: mov qword ptr [r8 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t768;
    *(uint8_t*)0x7fff001fee4e = t769;
    *(uint8_t*)0x7fff001fee4d = t770;
    *(uint8_t*)0x7fff001fee4c = t771;
    *(uint8_t*)0x7fff001fee4b = t772;
    *(uint8_t*)0x7fff001fee4a = t773;
    *(uint8_t*)0x7fff001fee49 = t774;
    *(uint64_t*)0x7fff001fee48 = v11329;

    // 0x140994250: mov qword ptr [r8 + 0x10], rdi
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v11342;

    // 0x14099425b: mov qword ptr [r8 + 0x18], rdi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v11355;

    // 0x140994266: mov qword ptr [r8 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t775;
    *(uint8_t*)0x7fff001fee76 = t776;
    *(uint8_t*)0x7fff001fee75 = t777;
    *(uint8_t*)0x7fff001fee74 = t778;
    *(uint8_t*)0x7fff001fee73 = t779;
    *(uint8_t*)0x7fff001fee72 = t780;
    *(uint8_t*)0x7fff001fee71 = t781;
    *(uint64_t*)0x7fff001fee70 = v11368;

    // 0x140994271: mov qword ptr [r8 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t782;
    *(uint8_t*)0x7fff001fee96 = t783;
    *(uint8_t*)0x7fff001fee95 = t784;
    *(uint8_t*)0x7fff001fee94 = t785;
    *(uint8_t*)0x7fff001fee93 = t786;
    *(uint8_t*)0x7fff001fee92 = t787;
    *(uint8_t*)0x7fff001fee91 = t788;
    *(uint64_t*)0x7fff001fee90 = v11381;

    // 0x14099427c: mov qword ptr [r8 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t789;
    *(uint8_t*)0x7fff001feece = t790;
    *(uint8_t*)0x7fff001feecd = t791;
    *(uint8_t*)0x7fff001feecc = t792;
    *(uint8_t*)0x7fff001feecb = t793;
    *(uint8_t*)0x7fff001feeca = t794;
    *(uint8_t*)0x7fff001feec9 = t795;
    *(uint64_t*)0x7fff001feec8 = v11394;

    // 0x14099428a: mov qword ptr [r8 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t796;
    *(uint8_t*)0x7fff001fef2e = t797;
    *(uint8_t*)0x7fff001fef2d = t798;
    *(uint8_t*)0x7fff001fef2c = t799;
    *(uint8_t*)0x7fff001fef2b = t800;
    *(uint8_t*)0x7fff001fef2a = t801;
    *(uint8_t*)0x7fff001fef29 = t802;
    *(uint64_t*)0x7fff001fef28 = v11407;

    // 0x140994291: mov qword ptr [r8 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t803;
    *(uint8_t*)0x7fff001fef36 = t804;
    *(uint8_t*)0x7fff001fef35 = t805;
    *(uint8_t*)0x7fff001fef34 = t806;
    *(uint8_t*)0x7fff001fef33 = t807;
    *(uint8_t*)0x7fff001fef32 = t808;
    *(uint8_t*)0x7fff001fef31 = t809;
    *(uint64_t*)0x7fff001fef30 = v10569;

    // 0x14099429c: mov qword ptr [r8 + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v11431;

    // 0x1409942a7: mov qword ptr [r8 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11444;

    // 0x1409942b2: mov qword ptr [r8 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t810;
    *(uint8_t*)0x7fff001fef96 = t811;
    *(uint8_t*)0x7fff001fef95 = t812;
    *(uint8_t*)0x7fff001fef94 = t813;
    *(uint8_t*)0x7fff001fef93 = t814;
    *(uint8_t*)0x7fff001fef92 = t815;
    *(uint8_t*)0x7fff001fef91 = t816;
    *(uint64_t*)0x7fff001fef90 = v11457;

    // 0x1409942bd: mov qword ptr [r8 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t817;
    *(uint8_t*)0x7fff001fef9e = t818;
    *(uint8_t*)0x7fff001fef9d = t819;
    *(uint8_t*)0x7fff001fef9c = t820;
    *(uint8_t*)0x7fff001fef9b = t821;
    *(uint8_t*)0x7fff001fef9a = t822;
    *(uint8_t*)0x7fff001fef99 = t823;
    *(uint64_t*)0x7fff001fef98 = v11470;

    // 0x1409942c4: mov qword ptr [r8 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v11003;

    // 0x1409942cb: mov qword ptr [r8 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v11011;

    // 0x1409942d7: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409944ba: mov qword ptr [rdi + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t824;
    *(uint8_t*)0x7fff001fefb6 = t825;
    *(uint8_t*)0x7fff001fefb5 = t826;
    *(uint8_t*)0x7fff001fefb4 = t827;
    *(uint8_t*)0x7fff001fefb3 = t828;
    *(uint8_t*)0x7fff001fefb2 = t829;
    *(uint8_t*)0x7fff001fefb1 = t830;
    *(uint64_t*)0x7fff001fefb0 = v11884;

    // 0x1409944d6: mov qword ptr [rdi + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v12127;

    // 0x1409944dd: mov qword ptr [rdi + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v12135;

    // 0x14099452f: mov qword ptr [rdi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xf8;
    *(uint8_t*)0x7fff001fefde = 0xe1;
    *(uint8_t*)0x7fff001fefdd = 0x75;
    *(uint8_t*)0x7fff001fefdc = 0xcf;
    *(uint8_t*)0x7fff001fefdb = 0xfd;
    *(uint8_t*)0x7fff001fefda = 0xb0;
    *(uint8_t*)0x7fff001fefd9 = 0xeb;
    *(uint64_t*)0x7fff001fefd8 = v12225;

    // 0x14217fdd5: push rbp
    *(uint8_t*)0x7fff001fee37 = t831;
    *(uint8_t*)0x7fff001fee36 = t832;
    *(uint8_t*)0x7fff001fee35 = t833;
    *(uint8_t*)0x7fff001fee34 = t834;
    *(uint8_t*)0x7fff001fee33 = t835;
    *(uint8_t*)0x7fff001fee32 = t836;
    *(uint8_t*)0x7fff001fee31 = t837;
    *(uint64_t*)0x7fff001fee30 = v12438;

    // 0x14217fde8: mov r9d, dword ptr [r12 + 0x170]
    *(bytes<0>*)<sym> = t838;

    // 0x14217fdf0: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t839;
    *(uint8_t*)0x7fff001fecfe = t840;
    *(uint8_t*)0x7fff001fecfd = t841;
    *(uint8_t*)0x7fff001fecfc = t842;
    *(uint8_t*)0x7fff001fecfb = t828;
    *(uint8_t*)0x7fff001fecfa = t829;
    *(uint8_t*)0x7fff001fecf9 = t830;
    *(uint64_t*)0x7fff001fecf8 = v12468;

    // 0x14217fe18: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb0e8451a96f5d897;

    // 0x14217fe21: mov dword ptr [rbp - 0xd8], edi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x14217fe33: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb0e8451a96f5d898;

    // 0x14217fe77: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0xc4;
    *(uint8_t*)0x7fff001fec5e = 0xa1;
    *(uint8_t*)0x7fff001fec5d = 0x89;
    *(uint8_t*)0x7fff001fec5c = 0xdf;
    *(uint8_t*)0x7fff001fec5b = 0xa5;
    *(uint8_t*)0x7fff001fec5a = 0x3e;
    *(uint8_t*)0x7fff001fec59 = 0xe;
    *(uint64_t*)0x7fff001fec58 = v12597;

    // 0x14217fe8b: mov qword ptr [rbp - 0x2a8], rdx
    *(uint8_t*)0x7fff001feb8f = 0xbe;
    *(uint8_t*)0x7fff001feb8e = 0x8a;
    *(uint8_t*)0x7fff001feb8d = 0x12;
    *(uint8_t*)0x7fff001feb8c = 0xf5;
    *(uint8_t*)0x7fff001feb8b = 0x9f;
    *(uint8_t*)0x7fff001feb8a = 0xdd;
    *(uint8_t*)0x7fff001feb89 = 0x9e;
    *(uint64_t*)0x7fff001feb88 = v12617;

    // 0x14217fe9b: mov qword ptr [rbp - 0x2b0], rdi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v12638;

    // 0x14217fec6: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t843;
    *(uint8_t*)0x7fff001fecf6 = t844;
    *(uint8_t*)0x7fff001fecf5 = t845;
    *(uint8_t*)0x7fff001fecf4 = t846;
    *(uint8_t*)0x7fff001fecf3 = t847;
    *(uint8_t*)0x7fff001fecf2 = t848;
    *(uint8_t*)0x7fff001fecf1 = t849;
    *(uint64_t*)0x7fff001fecf0 = v12669;

    // 0x14217fed1: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t850;
    *(uint8_t*)0x7fff001fec4e = t851;
    *(uint8_t*)0x7fff001fec4d = t852;
    *(uint8_t*)0x7fff001fec4c = t853;
    *(uint8_t*)0x7fff001fec4b = t854;
    *(uint8_t*)0x7fff001fec4a = t855;
    *(uint8_t*)0x7fff001fec49 = t856;
    *(uint64_t*)0x7fff001fec48 = v12688;

    // 0x14217fee2: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v12703;

    // 0x14217feee: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12716;

    // 0x14217fefa: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v12729;

    // 0x14217ff06: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t857;
    *(uint8_t*)0x7fff001fedd6 = t858;
    *(uint8_t*)0x7fff001fedd5 = t859;
    *(uint8_t*)0x7fff001fedd4 = t860;
    *(uint8_t*)0x7fff001fedd3 = t861;
    *(uint8_t*)0x7fff001fedd2 = t862;
    *(uint8_t*)0x7fff001fedd1 = t863;
    *(uint64_t*)0x7fff001fedd0 = v12742;

    // 0x14217ff12: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t864;
    *(uint8_t*)0x7fff001fed3e = t865;
    *(uint8_t*)0x7fff001fed3d = t866;
    *(uint8_t*)0x7fff001fed3c = t867;
    *(uint8_t*)0x7fff001fed3b = t868;
    *(uint8_t*)0x7fff001fed3a = t869;
    *(uint8_t*)0x7fff001fed39 = t870;
    *(uint64_t*)0x7fff001fed38 = v12755;

    // 0x14217ff21: mov qword ptr [rbp - 0x2c8], r9
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x1;
    *(uint8_t*)0x7fff001feb6b = 0x40;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x3d;
    *(uint64_t*)0x7fff001feb68 = v12768;

    // 0x14217ff30: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t871;
    *(uint8_t*)0x7fff001feda6 = t872;
    *(uint8_t*)0x7fff001feda5 = t873;
    *(uint8_t*)0x7fff001feda4 = t874;
    *(uint8_t*)0x7fff001feda3 = t875;
    *(uint8_t*)0x7fff001feda2 = t876;
    *(uint8_t*)0x7fff001feda1 = t877;
    *(uint64_t*)0x7fff001feda0 = v12781;

    // 0x14217ff3f: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t878;
    *(uint8_t*)0x7fff001fedb6 = t879;
    *(uint8_t*)0x7fff001fedb5 = t880;
    *(uint8_t*)0x7fff001fedb4 = t881;
    *(uint8_t*)0x7fff001fedb3 = t882;
    *(uint8_t*)0x7fff001fedb2 = t883;
    *(uint8_t*)0x7fff001fedb1 = t884;
    *(uint64_t*)0x7fff001fedb0 = v12794;

    // 0x14217ff53: mov qword ptr [rbp - 0x278], rdi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v12809;

    // 0x14217ff62: mov qword ptr [rbp - 0x280], rdi
    *(uint8_t*)0x7fff001febb7 = t885;
    *(uint8_t*)0x7fff001febb6 = t886;
    *(uint8_t*)0x7fff001febb5 = t887;
    *(uint8_t*)0x7fff001febb4 = t888;
    *(uint8_t*)0x7fff001febb3 = t889;
    *(uint8_t*)0x7fff001febb2 = t890;
    *(uint8_t*)0x7fff001febb1 = t891;
    *(uint64_t*)0x7fff001febb0 = v12822;

    // 0x14217ff71: mov qword ptr [rbp - 0x1e0], rdi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v12835;

    // 0x14217ff80: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v12848;

    // 0x14217ff8f: mov qword ptr [rbp - 0x2c0], rdi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v12861;

    // 0x14217ff9e: mov qword ptr [rbp - 0x2b8], rdi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v12874;

    // 0x14217ffaf: movdqu xmmword ptr [rdi + rsi], xmm0
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint8_t*)0x7fff001feb58 = 0x0;
    *(uint128_t*)0x7fff001feb50 = 0xbe8a12f59fdd9e9e;

    // 0x14217fff7: mov word ptr [r8 + rsi], di
    *(uint16_t*)0x7fff001feb50 = 0x20ae;

    // 0x14218004a: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001feb57 = 0xc1;
    *(uint8_t*)0x7fff001feb56 = 0x6a;
    *(uint8_t*)0x7fff001feb55 = 0xa3;
    *(uint8_t*)0x7fff001feb54 = 0x12;
    *(uint8_t*)0x7fff001feb53 = 0x60;
    *(uint8_t*)0x7fff001feb52 = 0x3a;
    *(uint8_t*)0x7fff001feb51 = 0x5e;
    *(uint64_t*)0x7fff001feb50 = v13041;

    // 0x142180075: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12577;

    // 0x1421800ac: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x608e986c88438bb2;

    // 0x1421800b3: mov dword ptr [rbp - 0x70], r13d
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1421800c5: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v13179;

    // 0x142180124: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x60;
    *(uint8_t*)0x7fff001fecd2 = 0x3a;
    *(uint8_t*)0x7fff001fecd1 = 0x5e;
    *(uint64_t*)0x7fff001fecd0 = v13276;

    // 0x142180163: mov dword ptr [rbp - 0x30], edi
    *(uint32_t*)0x7fff001fee00 = 0x603a5ee6;

    // 0x1421801a8: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1c618adcaab8f08a;

    // 0x1421801ae: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v13417;

    // 0x1421801d6: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = t892;
    *(uint8_t*)0x7fff001feb9e = t893;
    *(uint8_t*)0x7fff001feb9d = t894;
    *(uint8_t*)0x7fff001feb9c = t895;
    *(uint8_t*)0x7fff001feb9b = t896;
    *(uint8_t*)0x7fff001feb9a = t897;
    *(uint8_t*)0x7fff001feb99 = t898;
    *(uint64_t*)0x7fff001feb98 = v13465;

    // 0x1421801f3: cmp cl, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421801fd: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142180232: mov qword ptr [rbp - 0x290], r8
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v13605;

    // 0x14218029b: mov qword ptr [rbp - 0x2a0], r10
    *(uint8_t*)0x7fff001feb97 = t899;
    *(uint8_t*)0x7fff001feb96 = t900;
    *(uint8_t*)0x7fff001feb95 = t901;
    *(uint8_t*)0x7fff001feb94 = t902;
    *(uint8_t*)0x7fff001feb93 = t903;
    *(uint8_t*)0x7fff001feb92 = t904;
    *(uint8_t*)0x7fff001feb91 = t905;
    *(uint64_t*)0x7fff001feb90 = v13736;

    // 0x1421802c4: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v13787;

    // 0x1421802d2: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t906;
    *(uint8_t*)0x7fff001fed46 = t907;
    *(uint8_t*)0x7fff001fed45 = t908;
    *(uint8_t*)0x7fff001fed44 = t909;
    *(uint8_t*)0x7fff001fed43 = t910;
    *(uint8_t*)0x7fff001fed42 = t911;
    *(uint8_t*)0x7fff001fed41 = t912;
    *(uint64_t*)0x7fff001fed40 = v12701;

    // 0x142180311: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v13885;

    // 0x142180359: cmp r9, rax
    *(bytes<0>*)<sym> = t913;

    // 0x14218035f: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v13987;

    // 0x14218036e: and eax, esi
    *(bytes<0>*)<sym> = t914;

    // 0x142180370: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t915;
    *(uint8_t*)0x7fff001fece6 = t916;
    *(uint8_t*)0x7fff001fece5 = t917;
    *(uint8_t*)0x7fff001fece4 = t918;
    *(uint8_t*)0x7fff001fece3 = t919;
    *(uint8_t*)0x7fff001fece2 = t920;
    *(uint8_t*)0x7fff001fece1 = t921;
    *(uint64_t*)0x7fff001fece0 = v14005;

    // 0x14218037b: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0xf8;
    *(uint8_t*)0x7fff001fed9e = 0xe1;
    *(uint8_t*)0x7fff001fed9d = 0x75;
    *(uint8_t*)0x7fff001fed9c = 0xcf;
    *(uint8_t*)0x7fff001fed9b = 0xfd;
    *(uint8_t*)0x7fff001fed9a = 0xb0;
    *(uint8_t*)0x7fff001fed99 = 0xeb;
    *(uint64_t*)0x7fff001fed98 = v12481;

    // 0x142180388: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v14040;

    // 0x1421803a3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t922;
    *(uint8_t*)0x7fff001fee26 = t923;
    *(uint8_t*)0x7fff001fee25 = t924;
    *(uint8_t*)0x7fff001fee24 = t925;
    *(uint8_t*)0x7fff001fee23 = t926;
    *(uint8_t*)0x7fff001fee22 = t927;
    *(uint8_t*)0x7fff001fee21 = t928;
    *(uint64_t*)0x7fff001fee20 = v14072;

    // 0x1421803f8: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421803fc: cmp bl, sil
    *(bytes<0>*)<sym> = 0x16;

    // 0x142180431: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v14307;

    // 0x142180449: cmp bl, sil
    *(bytes<0>*)<sym> = 0x16;

    // 0x142180455: mov dword ptr [rbp - 0x34], edi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x142180458: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142180460: mov dword ptr [rbp - 0x1b0], eax
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1421804c5: mov dword ptr [rbp - 0x1c0], r9d
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x1421804cc: cmp r9b, al
    *(bytes<0>*)<sym> = 0xfa;

    // 0x1421804d3: cmp r13b, dl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1421804e1: mov dword ptr [rbp - 0x1bc], eax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x142180520: mov dword ptr [rbp - 0x118], edi
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x14218052f: mov dword ptr [rbp - 0x110], edi
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x14218053f: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x142180551: mov dword ptr [rbp - 0x130], ebx
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x142180560: mov dword ptr [rbp - 0x1c8], ecx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x142180566: cmp cl, dl
    *(bytes<0>*)<sym> = 0xe6;

    // 0x14218056c: cmp r13b, al
    *(bytes<0>*)<sym> = 0x10;

    // 0x142180576: mov dword ptr [rbp - 0x1c4], eax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint32_t*)0x7fff001fec6c = 0x1;

    // 0x142180598: mov qword ptr [rbp - 0x288], r12
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x7f;
    *(uint8_t*)0x7fff001febac = 0xff;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x1f;
    *(uint8_t*)0x7fff001feba9 = 0xee;
    *(uint64_t*)0x7fff001feba8 = v12428;

    // 0x1421805b9: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v14915;

    // 0x1421805df: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v14970;

    // 0x142180601: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v15017;

    // 0x142180608: cmp cl, r12b
    *(bytes<0>*)<sym> = 0xee;

    // 0x142180612: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x8;

    // 0x14218061c: mov qword ptr [rbp - 0x258], rdi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v15069;

    // 0x142180664: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v15159;

    // 0x14218066b: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142180672: cmp bl, dil
    *(bytes<0>*)<sym> = 0x16;

    // 0x14218067d: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v15209;

    // 0x14218069b: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0xc1;
    *(uint8_t*)0x7fff001fed86 = 0x6a;
    *(uint8_t*)0x7fff001fed85 = 0xa3;
    *(uint8_t*)0x7fff001fed84 = 0x12;
    *(uint64_t*)0x7fff001fed80 = v14425;

    // 0x1421806ac: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v14429;

    // 0x1421806f2: mov qword ptr [rbp - 0x270], r8
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v15366;

    // 0x1421806f9: cmp r8b, sil
    *(bytes<0>*)<sym> = 0xfd;

    // 0x142180700: cmp bl, cl
    *(bytes<0>*)<sym> = 0xf9;

    // 0x142180709: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v15416;

    // 0x142180724: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v14968;

    // 0x142180770: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v15560;

    // 0x142180777: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14218077e: cmp bl, cl
    *(bytes<0>*)<sym> = 0x16;

    // 0x142180787: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v15610;

    // 0x1421807ce: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v15693;

    // 0x142180801: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v15759;

    // 0x14218081b: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x6e5f974b;

    // 0x142180853: cmp sil, dil
    *(bytes<0>*)<sym> = 0xfa;

    // 0x142180859: cmp bl, dil
    *(bytes<0>*)<sym> = 0x10;

    // 0x142180885: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v15964;

    // 0x14218088f: cmp bl, al
    *(bytes<0>*)<sym> = 0x16;

    // 0x14218089b: mov dword ptr [rbp - 0xd0], edx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1421808a1: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421808ac: mov dword ptr [rbp - 0x1ac], eax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x1421808f5: mov dword ptr [rbp - 0x18c], esi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x1421808fb: cmp sil, al
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142180901: cmp bl, al
    *(bytes<0>*)<sym> = 0x14;

    // 0x142180908: mov dword ptr [rbp - 0x188], eax
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x1;

    // 0x14218094a: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v15551;

    // 0x14218097e: cmp bl, cl
    *(bytes<0>*)<sym> = 0x16;

    // 0x142180986: mov dword ptr [rbp - 0x1b8], edx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x14218098c: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142180993: mov dword ptr [rbp - 0x1b4], eax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x1421809ff: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xc1;
    *(uint8_t*)0x7fff001fed7e = 0x3b;
    *(uint8_t*)0x7fff001fed7d = 0x10;
    *(uint8_t*)0x7fff001fed7c = 0xc9;
    *(uint64_t*)0x7fff001fed78 = v16541;

    // 0x142180a39: cmp dl, bl
    *(bytes<0>*)<sym> = 0xe2;

    // 0x142180a40: cmp bl, cl
    *(bytes<0>*)<sym> = 0x14;

    // 0x142180a66: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v16739;

    // 0x142180a72: mov dword ptr [rbp - 0x1a4], edx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x142180a78: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142180a7e: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x16;

    // 0x142180a88: mov dword ptr [rbp - 0x1a0], eax
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x142180adf: mov dword ptr [rbp - 0x128], r8d
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x142180ae6: cmp r8b, dl
    *(bytes<0>*)<sym> = 0xf6;

    // 0x142180aeb: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142180af3: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x1;

    // 0x142180b2b: cmp bl, al
    *(bytes<0>*)<sym> = 0x16;

    // 0x142180b39: mov dword ptr [rbp - 0x194], edx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x142180b3f: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142180b47: mov dword ptr [rbp - 0x190], eax
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x142180b9b: mov qword ptr [rbp - 0x240], r8
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v17240;

    // 0x142180ba2: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142180ba7: cmp bl, cl
    *(bytes<0>*)<sym> = 0x16;

    // 0x142180baf: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v17290;

    // 0x142180c11: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v17416;

    // 0x142180c18: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142180c1e: cmp bl, al
    *(bytes<0>*)<sym> = 0x16;

    // 0x142180c25: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v17466;

    // 0x142180c93: cmp bl, dl
    *(bytes<0>*)<sym> = 0xf7;

    // 0x142180c9c: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v17621;

    // 0x142180ca3: cmp r10b, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x142180cab: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v17655;

    // 0x142180cfe: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v17765;

    // 0x142180d05: cmp r8b, al
    *(bytes<0>*)<sym> = 0xe6;

    // 0x142180d0b: cmp bl, al
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142180d20: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v17824;

    // 0x142180d99: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xc4;
    *(uint8_t*)0x7fff001fed06 = 0x9b;
    *(uint8_t*)0x7fff001fed05 = 0x42;
    *(uint8_t*)0x7fff001fed04 = 0x56;
    *(uint8_t*)0x7fff001fed03 = 0x31;
    *(uint8_t*)0x7fff001fed02 = 0x50;
    *(uint8_t*)0x7fff001fed01 = 0xde;
    *(uint64_t*)0x7fff001fed00 = v17974;

    // 0x142180ddd: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t929;
    *(uint8_t*)0x7fff001fee1e = t930;
    *(uint8_t*)0x7fff001fee1d = t931;
    *(uint8_t*)0x7fff001fee1c = t932;
    *(uint8_t*)0x7fff001fee1b = t933;
    *(uint8_t*)0x7fff001fee1a = t934;
    *(uint8_t*)0x7fff001fee19 = t935;
    *(uint64_t*)0x7fff001fee18 = v18047;

    // 0x142180e27: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t936;
    *(uint8_t*)0x7fff001fec2e = t937;
    *(uint8_t*)0x7fff001fec2d = t938;
    *(uint8_t*)0x7fff001fec2c = t939;
    *(uint8_t*)0x7fff001fec2b = t940;
    *(uint8_t*)0x7fff001fec2a = t941;
    *(uint8_t*)0x7fff001fec29 = t942;
    *(uint64_t*)0x7fff001fec28 = v18137;

    // 0x142180e72: mov dword ptr [rbp - 0x184], ecx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = t943;
    *(uint32_t*)0x7fff001fecac = t944;

    // 0x142180eb4: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t945;
    *(uint8_t*)0x7fff001fec36 = t946;
    *(uint8_t*)0x7fff001fec35 = t947;
    *(uint8_t*)0x7fff001fec34 = t948;
    *(uint8_t*)0x7fff001fec33 = t949;
    *(uint8_t*)0x7fff001fec32 = t950;
    *(uint8_t*)0x7fff001fec31 = t951;
    *(uint64_t*)0x7fff001fec30 = v18302;

    // 0x142180f0c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf328dd158b1010a3;

    // 0x142180f13: mov dword ptr [rbp - 0x180], edi
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x1;

    // 0x142180f59: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x17ff940244da25af;

    // 0x142180f60: mov dword ptr [rbp - 0x17c], r8d
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint32_t*)0x7fff001fecb4 = 0x1;

    // 0x142180fa6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xee85761fdb5e81f2;

    // 0x142180fac: mov dword ptr [rbp - 0x178], edx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x1;

    // 0x142180fe7: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142180fff: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x751e3c9adeaba62f;

    // 0x142181006: mov dword ptr [rbp - 0x174], edi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint32_t*)0x7fff001fecbc = 0x1;

    // 0x142181012: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x142181055: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe7989e4665be8fef;

    // 0x14218105c: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v18812;

    // 0x142181066: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1421810b1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7a410c7beeb1b94a;

    // 0x1421810b7: mov dword ptr [rbp - 0x170], ebx
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x1;

    // 0x1421810c3: mov dword ptr [rbp - 0x1a8], edi
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x142181103: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5f046bb681ed82d5;

    // 0x14218110a: mov dword ptr [rbp - 0x16c], esi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint32_t*)0x7fff001fecc4 = 0x1;

    // 0x142181116: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19043;

    // 0x14218115c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x13b61111a9421cc4;

    // 0x142181163: mov dword ptr [rbp - 0x168], edi
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x1;

    // 0x14218116f: mov dword ptr [rbp - 0x19c], esi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x1421811b4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa2a42040d36437c1;

    // 0x1421811bb: mov dword ptr [rbp - 0x164], esi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint32_t*)0x7fff001feccc = 0x1;

    // 0x1421811c6: mov dword ptr [rbp - 0x198], edx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x1421812be: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v19548;

    // 0x1421812e5: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v19568;

    // 0x1421812fc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19620;

    // 0x14218130f: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v19651;

    // 0x142181342: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t952;
    *(uint8_t*)0x7fff001fed2e = t953;
    *(uint8_t*)0x7fff001fed2d = t954;
    *(uint8_t*)0x7fff001fed2c = t955;
    *(uint8_t*)0x7fff001fed2b = t956;
    *(uint8_t*)0x7fff001fed2a = t957;
    *(uint8_t*)0x7fff001fed29 = t958;
    *(uint64_t*)0x7fff001fed28 = v19717;

    // 0x142181362: mov eax, r11d
    *(bytes<0>*)<sym> = t959;

    // 0x142181365: and eax, edi
    *(bytes<0>*)<sym> = t960;

    // 0x142181481: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v20080;

    // 0x142181509: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v20271;

    // 0x142181510: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t961;
    *(uint8_t*)0x7fff001fed36 = t962;
    *(uint8_t*)0x7fff001fed35 = t963;
    *(uint8_t*)0x7fff001fed34 = t964;
    *(uint8_t*)0x7fff001fed33 = t965;
    *(uint8_t*)0x7fff001fed32 = t966;
    *(uint8_t*)0x7fff001fed31 = t967;
    *(uint64_t*)0x7fff001fed30 = v20293;

    // 0x142181550: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v20365;

    // 0x142181554: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t968;
    *(uint8_t*)0x7fff001fee16 = t969;
    *(uint8_t*)0x7fff001fee15 = t970;
    *(uint8_t*)0x7fff001fee14 = t971;
    *(uint8_t*)0x7fff001fee13 = t972;
    *(uint8_t*)0x7fff001fee12 = t973;
    *(uint8_t*)0x7fff001fee11 = t974;
    *(uint64_t*)0x7fff001fee10 = v19786;

    // 0x142181562: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t975;
    *(uint8_t*)0x7fff001fedde = t976;
    *(uint8_t*)0x7fff001feddd = t977;
    *(uint8_t*)0x7fff001feddc = t978;
    *(uint8_t*)0x7fff001feddb = t979;
    *(uint8_t*)0x7fff001fedda = t980;
    *(uint8_t*)0x7fff001fedd9 = t981;
    *(uint64_t*)0x7fff001fedd8 = v20408;

    // 0x1421815b2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t982;
    *(uint8_t*)0x7fff001fed46 = t983;
    *(uint8_t*)0x7fff001fed45 = t984;
    *(uint8_t*)0x7fff001fed44 = t985;
    *(uint8_t*)0x7fff001fed43 = t986;
    *(uint8_t*)0x7fff001fed42 = t987;
    *(uint8_t*)0x7fff001fed41 = t988;
    *(uint64_t*)0x7fff001fed40 = v20484;

    // 0x142181986: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0xff;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v21649;

    // 0x142181a15: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x8e;
    *(uint8_t*)0x7fff001fed96 = 0xe1;
    *(uint8_t*)0x7fff001fed95 = 0x7a;
    *(uint8_t*)0x7fff001fed94 = 0x3e;
    *(uint8_t*)0x7fff001fed93 = 0x98;
    *(uint8_t*)0x7fff001fed92 = 0xf8;
    *(uint8_t*)0x7fff001fed91 = 0x2e;
    *(uint64_t*)0x7fff001fed90 = v21786;

    // 0x142181a37: or edi, r13d
    *(bytes<0>*)<sym> = t989;

    // 0x142181a3a: and edi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t990;

    // 0x142181a3d: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t991;
    *(uint8_t*)0x7fff001fedee = t992;
    *(uint8_t*)0x7fff001feded = t993;
    *(uint8_t*)0x7fff001fedec = t994;
    *(uint8_t*)0x7fff001fedeb = t995;
    *(uint8_t*)0x7fff001fedea = t996;
    *(uint8_t*)0x7fff001fede9 = t997;
    *(uint64_t*)0x7fff001fede8 = v21838;

    // 0x142181a62: mov eax, dword ptr [rbp - 0x184]
    *(bytes<0>*)<sym> = t944;

    // 0x142181a68: and eax, edx
    *(bytes<0>*)<sym> = t998;

    // 0x142181a74: or esi, edx
    *(bytes<0>*)<sym> = t999;

    // 0x142181a82: or eax, esi
    *(bytes<0>*)<sym> = t1000;

    // 0x142181a8a: or edx, eax
    *(bytes<0>*)<sym> = t1001;

    // 0x142181a92: or eax, edx
    *(bytes<0>*)<sym> = t1002;

    // 0x142181aa0: or edx, eax
    *(bytes<0>*)<sym> = t1003;

    // 0x142181aae: or edx, eax
    *(bytes<0>*)<sym> = t1004;

    // 0x142181ab3: and edx, eax
    *(bytes<0>*)<sym> = t1005;

    // 0x142181ab5: and edx, 1
    *(bytes<0>*)<sym> = t1006;

    // 0x142181ab8: or edx, edi
    *(bytes<0>*)<sym> = t1007;

    // 0x142181aba: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t1008;
    *(uint8_t*)0x7fff001fede6 = t1009;
    *(uint8_t*)0x7fff001fede5 = t1010;
    *(uint8_t*)0x7fff001fede4 = t1011;
    *(uint8_t*)0x7fff001fede3 = t1012;
    *(uint8_t*)0x7fff001fede2 = t1013;
    *(uint8_t*)0x7fff001fede1 = t1014;
    *(uint64_t*)0x7fff001fede0 = v22009;

    // 0x142181b0e: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v22058;

    // 0x142181b1d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t1015;
    *(uint8_t*)0x7fff001fedc6 = t1016;
    *(uint8_t*)0x7fff001fedc5 = t1017;
    *(uint8_t*)0x7fff001fedc4 = t1018;
    *(uint8_t*)0x7fff001fedc3 = t1019;
    *(uint8_t*)0x7fff001fedc2 = t1020;
    *(uint8_t*)0x7fff001fedc1 = t1021;
    *(uint64_t*)0x7fff001fedc0 = v22153;

    // 0x142181b24: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t1022;
    *(uint8_t*)0x7fff001fecde = t1023;
    *(uint8_t*)0x7fff001fecdd = t1024;
    *(uint8_t*)0x7fff001fecdc = t1025;
    *(uint8_t*)0x7fff001fecdb = t1026;
    *(uint8_t*)0x7fff001fecda = t1027;
    *(uint8_t*)0x7fff001fecd9 = t1028;
    *(uint64_t*)0x7fff001fecd8 = v22172;

    // 0x142181b4c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t1029;
    *(uint8_t*)0x7fff001fedd6 = t1030;
    *(uint8_t*)0x7fff001fedd5 = t1031;
    *(uint8_t*)0x7fff001fedd4 = t1032;
    *(uint8_t*)0x7fff001fedd3 = t1033;
    *(uint8_t*)0x7fff001fedd2 = t1034;
    *(uint8_t*)0x7fff001fedd1 = t1035;
    *(uint64_t*)0x7fff001fedd0 = v22207;

    // 0x142181bb6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t1036;
    *(uint8_t*)0x7fff001fee26 = t1037;
    *(uint8_t*)0x7fff001fee25 = t1038;
    *(uint8_t*)0x7fff001fee24 = t1039;
    *(uint8_t*)0x7fff001fee23 = t1040;
    *(uint8_t*)0x7fff001fee22 = t1041;
    *(uint8_t*)0x7fff001fee21 = t1042;
    *(uint64_t*)0x7fff001fee20 = v22281;

    // 0x142181bbd: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t1043;
    *(uint8_t*)0x7fff001fed3e = t1044;
    *(uint8_t*)0x7fff001fed3d = t1045;
    *(uint8_t*)0x7fff001fed3c = t1046;
    *(uint8_t*)0x7fff001fed3b = t1047;
    *(uint8_t*)0x7fff001fed3a = t1048;
    *(uint8_t*)0x7fff001fed39 = t1049;
    *(uint64_t*)0x7fff001fed38 = v22305;

    // 0x142181bf7: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t1050;
    *(uint8_t*)0x7fff001feda6 = t1051;
    *(uint8_t*)0x7fff001feda5 = t1052;
    *(uint8_t*)0x7fff001feda4 = t1053;
    *(uint8_t*)0x7fff001feda3 = t1054;
    *(uint8_t*)0x7fff001feda2 = t1055;
    *(uint8_t*)0x7fff001feda1 = t1056;
    *(uint64_t*)0x7fff001feda0 = v22374;

    // 0x142181d46: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t1057;
    *(uint8_t*)0x7fff001fed76 = t1058;
    *(uint8_t*)0x7fff001fed75 = t1059;
    *(uint8_t*)0x7fff001fed74 = t1060;
    *(uint8_t*)0x7fff001fed73 = t1061;
    *(uint8_t*)0x7fff001fed72 = t1062;
    *(uint8_t*)0x7fff001fed71 = t1063;
    *(uint64_t*)0x7fff001fed70 = v22734;

    // 0x142181d63: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x142181e67: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v23089;
```
