# Devirtualized pseudocode — chain bdll_1803be75b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803be75b` |
| seed | `0xd71d11fd2a195408` |
| insns_emulated | `4000` |
| expected_insns | `2456` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180f865fc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3524 |
| raw mem_writes | 3945 |
| stmts after lifting | 7469 |
| constant-only writes before fold | 4766 |
| constant-only writes after fold  | 4766 |
| byte-stores coalesced | 420 |
| stmts killed by DCE | 3855 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x5212355f9b53e556
   rcx = 0x1c753a57c4
   rdx = 0x0
   r12 = 0x1fffffffff
   r13 = 0x7fff001ff000
   rsp = 0x7fff001feac8
   rip = 0x180f865ff
```

## CSE common sub-expressions

```
    t1 = (v3083 + v3407)
    t2 = (v3085 + v3407)
    t3 = (v8006 * v8008)
    t4 = (v8020 * v8016)
    t5 = (v8022 + v8010)
    t6 = (v8034 * v8016)
    t7 = (v8042 * v8008)
    t8 = (v8044 + v8036)
    t9 = (v8008 * v8040)
   t10 = (v8213 + v8036)
   t11 = (v8215 + v8209)
   t12 = (v8247 + v8239)
   t13 = (v8458 + v8456)
   t14 = (v8460 + v8419)
   t15 = (v8552 * v8458)
   t16 = (v8554 - v8593)
   t17 = (v8558 + v8597)
   t18 = (v8462 - v8593)
   t19 = (v8593 + v8413)
   t20 = (v8651 + v8643)
   t21 = (v8756 * v8758)
   t22 = (v8748 + v8758)
   t23 = (v8760 + v8748)
   t24 = (v8766 - v8784)
   t25 = (v8764 - v8784)
   t26 = (v8774 + v8784)
   t27 = (v9016 + v9012)
   t28 = (v9052 - v9045)
   t29 = (v9062 + v9054)
   t30 = (v9087 + v9081)
   t31 = (v9204 * v9206)
   t32 = (v9232 * v9206)
   t33 = (v9252 + v9224)
   t34 = (v9275 * v9277)
   t35 = (v9279 + v9283)
   t36 = (v9283 + v9277)
   t37 = (v9414 - v9309)
   t38 = (v9434 + v9309)
   t39 = (v10644 & v10642)
   t40 = (0x8 + v10627)
   t41 = (v10653 & v10642)
   t42 = (v10627 >> 0x28)
   t43 = zext<?>(v10677)
   t44 = (v10678 << 0x28)
   t45 = (v10686 | v10655)
   t46 = (v10746 - v10693)
   t47 = (v10826 ^ v10822)
   t48 = (v10828 * v10822)
   t49 = (v10839 >> 0x3c)
   t50 = (v10848 >> 0x20)
   t51 = (v10850 >> (zext<64>(extract<7:0>(v10841)) & 0x3f))
   t52 = (v10866 ^ v10864)
   t53 = (v10868 * v10864)
   t54 = (v10879 >> 0x3c)
   t55 = (v10888 >> 0x20)
   t56 = (v10890 >> (zext<64>(extract<7:0>(v10881)) & 0x3f))
   t57 = (v10857 ^ v10835)
   t58 = (v10904 * v10822)
   t59 = (v10897 ^ v10875)
   t60 = (v10915 * v10864)
   t61 = (v10911 ^ v10922)
   t62 = (v10935 ^ v10926)
   t63 = (v10946 ^ v10944)
   t64 = (v10961 * v10944)
   t65 = (v10972 >> 0x3c)
   t66 = (v10981 >> 0x20)
   t67 = (v10983 >> (zext<64>(extract<7:0>(v10974)) & 0x3f))
   t68 = (v10990 ^ v10968)
   t69 = (v10997 * v10944)
   t70 = (v11004 ^ v10933)
   t71 = (v11028 ^ v11021)
   t72 = (v11039 ^ v11037)
   t73 = (v11041 * v11037)
   t74 = (v11052 >> 0x3c)
   t75 = (v11061 >> 0x20)
   t76 = (v11063 >> (zext<64>(extract<7:0>(v11054)) & 0x3f))
   t77 = (v11030 | v10937)
   t78 = (v11070 ^ v11048)
   t79 = (v11084 * v11037)
   t80 = (v11091 ^ v11008)
   t81 = (v11102 ^ v11095)
   t82 = (v11104 | v11077)
   t83 = concat(0x0, ((v11116 == 1) ? 0x1 : 0x0))
   t84 = (v12033 ^ v12031)
   t85 = (v12035 * v12031)
   t86 = (v12046 >> 0x3c)
   t87 = (v12055 >> 0x20)
   t88 = (v12057 >> (zext<64>(extract<7:0>(v12048)) & 0x3f))
   t89 = (v12064 ^ v12042)
   t90 = (v12080 ^ v12078)
   t91 = (v12082 * v12078)
   t92 = (v12093 >> 0x3c)
   t93 = (v12102 >> 0x20)
   t94 = (v12104 >> (zext<64>(extract<7:0>(v12095)) & 0x3f))
   t95 = (v12071 * v12031)
   t96 = (v12111 ^ v12089)
   t97 = (v12122 * v12078)
   t98 = (v12135 ^ v12133)
   t99 = (v12137 * v12133)
  t100 = (v12148 >> 0x3c)
  t101 = (v12157 >> 0x20)
  t102 = (v12159 >> (zext<64>(extract<7:0>(v12150)) & 0x3f))
  t103 = (v12166 ^ v12144)
  t104 = (v12173 * v12133)
  t105 = (v12180 ^ v12118)
  t106 = (v12191 ^ v12184)
  t107 = (v12202 ^ v12200)
  t108 = (v12204 * v12200)
  t109 = (v12215 >> 0x3c)
  t110 = (v12224 >> 0x20)
  t111 = (v12226 >> (zext<64>(extract<7:0>(v12217)) & 0x3f))
  t112 = (v12233 ^ v12211)
  t113 = (v12240 * v12200)
  t114 = (v12247 ^ v12118)
  t115 = (v12258 ^ v12251)
  t116 = (v12129 ^ v12118)
  t117 = (v12285 + v12267)
  t118 = (v12260 | v12193)
  t119 = concat(0x0, ((v12307 == 1) ? 0x1 : 0x0))
  t120 = (v11379 ^ v12324)
  t121 = (v12326 * v12324)
  t122 = (v12337 >> 0x3c)
  t123 = (v12346 >> 0x20)
  t124 = (v12348 >> (zext<64>(extract<7:0>(v12339)) & 0x3f))
  t125 = (v12355 ^ v12333)
  t126 = (v12377 * v12324)
  t127 = (v12384 ^ v12118)
  t128 = concat(0x0, ((v12403 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v12409)
  t130 = (v12287 * v12417)
  t131 = (v12636 - v12623)
  t132 = (v12855 - v12847)
  t133 = (v12865 + v12857)
  t134 = (v13091 - v12879)
  t135 = (v13313 - v12879)
  t136 = (v13331 + v13323)
  t137 = (v13343 ^ v13341)
  t138 = (v13345 * v13341)
  t139 = (v13356 >> 0x3c)
  t140 = (v13365 >> 0x20)
  t141 = (v13367 >> (zext<64>(extract<7:0>(v13358)) & 0x3f))
  t142 = (v13374 ^ v13352)
  t143 = (v13381 * v13341)
  t144 = (v13388 ^ v10933)
  t145 = (v13424 - v12879)
  t146 = (v13474 - v13416)
  t147 = (v13496 + v13488)
  t148 = (v13416 + v11247)
  t149 = (v13522 + v13514)
  t150 = (v13592 * v13594)
  t151 = (v13634 - v11351)
  t152 = (v13692 * v13594)
  t153 = (v13688 + v13694)
  t154 = (v13706 + v13698)
  t155 = (v13718 + v13694)
  t156 = (v13730 + v13722)
  t157 = (v13740 * v13594)
  t158 = (v13742 * v13664)
  t159 = (v13913 * v13915)
  t160 = (v13957 - v13959)
  t161 = (v14036 * v13955)
  t162 = (v13955 - v14028)
  t163 = (v14102 - v14104)
  t164 = (v14038 - v14028)
  t165 = (v14207 * v14209)
  t166 = (v14237 * v14239)
  t167 = (v14454 - v14452)
  t168 = (v14464 + v14456)
  t169 = (v14488 - v14480)
  t170 = (v14504 - v14480)
  t171 = (v14522 + v14514)
  t172 = (v14570 - v14562)
  t173 = (v14635 * v12410)
  t174 = (v14641 + v14637)
  t175 = (v14665 + v14657)
  t176 = (v14702 + v14694)
  t177 = (v14724 + v14716)
  t178 = (v14746 + v14738)
  t179 = (v14773 + v14771)
  t180 = (v14781 * v14771)
  t181 = (v14783 + v14773)
  t182 = (v14787 - v14777)
  t183 = (v14777 + v14297)
  t184 = (v14811 + v14803)
  t185 = (v14846 * v14848)
  t186 = (v15168 - v14480)
  t187 = (v15206 + v15204)
  t188 = (v14480 + v11247)
  t189 = (v15240 + v15232)
  t190 = (v15273 * v15275)
  t191 = (v15281 + v15275)
  t192 = (v15277 + v11286)
  t193 = (v15357 + v15349)
  t194 = (v15359 + v13536)
  t195 = (v16567 - v16565)
  t196 = (v16577 - v16558)
  t197 = (v16587 + v16579)
  t198 = (v16558 + v16565)
  t199 = (v16601 + v16597)
  t200 = (v16637 - v16630)
  t201 = (v16647 + v16639)
  t202 = (v16630 + v16565)
  t203 = (v16661 + v16657)
  t204 = (v16808 - v16806)
  t205 = (v16818 - v16799)
  t206 = (v16828 + v16820)
  t207 = (v16799 + v16806)
  t208 = (v16842 + v16838)
  t209 = (v16878 - v16871)
  t210 = (v16888 + v16880)
  t211 = (v16871 + v16565)
  t212 = (v16902 + v16898)
  t213 = (v16949 - v16942)
  t214 = (v16959 + v16951)
  t215 = (v16942 + v16806)
  t216 = (v16973 + v16969)
  t217 = (v16569 - v17002)
  t218 = (v17017 + v17009)
  t219 = (v17002 + v16565)
  t220 = (v17031 + v17027)
  t221 = (v16810 - v17060)
  t222 = (v17075 + v17067)
  t223 = (v17060 + v16806)
  t224 = (v17102 + v17085)
  t225 = (v17089 - v16312)
  t226 = (v17250 + v17243)
  t227 = (v17278 + v17270)
  t228 = (v17334 ^ v17332)
  t229 = (v17336 * v17332)
  t230 = (v17347 >> 0x3c)
  t231 = (v17356 >> 0x20)
  t232 = (v17358 >> (zext<64>(extract<7:0>(v17349)) & 0x3f))
  t233 = (v17365 ^ v17343)
  t234 = (v17382 * v17332)
  t235 = (v17395 ^ v17393)
  t236 = (v17397 * v17393)
  t237 = (v17408 >> 0x3c)
  t238 = (v17417 >> 0x20)
  t239 = (v17419 >> (zext<64>(extract<7:0>(v17410)) & 0x3f))
  t240 = (v17435 ^ v17433)
  t241 = (v17437 * v17433)
  t242 = (v17448 >> 0x3c)
  t243 = (v17457 >> 0x20)
  t244 = (v17459 >> (zext<64>(extract<7:0>(v17450)) & 0x3f))
  t245 = (v17426 ^ v17404)
  t246 = (v17473 * v17393)
  t247 = (v17466 ^ v17444)
  t248 = (v17484 * v17433)
  t249 = (v17571 - v17575)
  t250 = -(v17627)
  t251 = (v17671 ^ v17389)
  t252 = (v17691 + v17673)
  t253 = (v17491 ^ v17389)
  t254 = (v17708 ^ v17701)
  t255 = concat(0x0, ((v17722 == 0) ? 0x1 : 0x0))
  t256 = (v17739 ^ v17737)
  t257 = (v17741 * v17737)
  t258 = (v17752 >> 0x3c)
  t259 = (v17761 >> 0x20)
  t260 = (v17763 >> (zext<64>(extract<7:0>(v17754)) & 0x3f))
  t261 = (v17770 ^ v17748)
  t262 = (v17777 * v17737)
  t263 = (v17784 ^ v17389)
  t264 = (v17795 ^ v17788)
  t265 = concat(0x0, ((v17809 == 0) ? 0x1 : 0x0))
  t266 = (v17804 | v17717)
  t267 = concat(0x0, ((v17836 == 1) ? 0x1 : 0x0))
  t268 = (v17330 ^ v17840)
  t269 = (v17842 * v17840)
  t270 = (v17853 >> 0x3c)
  t271 = (v17862 >> 0x20)
  t272 = (v17864 >> (zext<64>(extract<7:0>(v17855)) & 0x3f))
  t273 = (v17871 ^ v17849)
  t274 = (v17878 * v17840)
  t275 = (v17885 ^ v17389)
  t276 = concat(0x0, ((v17918 == 0) ? 0x1 : 0x0))
  t277 = concat(0x0, ((v17918 == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v17977)
  t279 = (v17693 * v17978)
  t280 = (v18180 - v18141)
  t281 = (v18386 - v18378)
  t282 = (v18396 + v18388)
  t283 = (v18651 - v18410)
  t284 = (v18867 - v18410)
  t285 = (v18885 + v18877)
  t286 = (v18899 ^ v18895)
  t287 = (v18901 * v18895)
  t288 = (v18912 >> 0x3c)
  t289 = (v18921 >> 0x20)
  t290 = (v18923 >> (zext<64>(extract<7:0>(v18914)) & 0x3f))
  t291 = (v18930 ^ v18908)
  t292 = (v18946 ^ v18944)
  t293 = (v18948 * v18944)
  t294 = (v18959 >> 0x3c)
  t295 = (v18968 >> 0x20)
  t296 = (v18970 >> (zext<64>(extract<7:0>(v18961)) & 0x3f))
  t297 = (v18937 * v18895)
  t298 = (v18977 ^ v18955)
  t299 = (v18988 * v18944)
  t300 = (v19022 - v19014)
  t301 = (v18984 ^ v18995)
  t302 = (v19072 ^ v19070)
  t303 = (v19074 * v19070)
  t304 = (v19085 >> 0x3c)
  t305 = (v19094 >> 0x20)
  t306 = (v19096 >> (zext<64>(extract<7:0>(v19087)) & 0x3f))
  t307 = (v19103 ^ v19081)
  t308 = (v19300 * v19070)
  t309 = (v19307 ^ v18995)
  t310 = (v19334 ^ v19332)
  t311 = (v19336 * v19332)
  t312 = (v19347 >> 0x3c)
  t313 = (v19356 >> 0x20)
  t314 = (v19358 >> (zext<64>(extract<7:0>(v19349)) & 0x3f))
  t315 = (v19365 ^ v19343)
  t316 = (v19387 * v19332)
  t317 = (v19394 ^ v18995)
  t318 = concat(0x0, ((v19413 == 1) ? 0x1 : 0x0))
  t319 = (v19434 ^ v19421)
  t320 = (v19436 * v19421)
  t321 = (v19447 >> 0x3c)
  t322 = (v19456 >> 0x20)
  t323 = (v19458 >> (zext<64>(extract<7:0>(v19449)) & 0x3f))
  t324 = (v19465 ^ v19443)
  t325 = (v19487 * v19421)
  t326 = (v19494 ^ v18995)
  t327 = (v19516 - v18410)
  t328 = (v19550 + v19542)
  t329 = (v19014 + v19112)
  t330 = (v19576 + v19568)
  t331 = concat(extract<63:8>(v19542), ((v19326 == 1) ? 0x1 : 0x0))
  t332 = concat(extract<63:8>(v19542), (((v19326 == 1) ? 0x1 : 0x0) & ((v19064 == 1) ? 0x1 : 0x0)))
  t333 = concat(extract<63:8>(v19542), ((((v19326 == 1) ? 0x1 : 0x0) & ((v19064 == 1) ? 0x1 : 0x0)) & ((v19413 == 1) ? 0x1 : 0x0)))
  t334 = zext<?>(v19603)
  t335 = (v19660 ^ v17627)
  t336 = -(v19668)
  t337 = concat(extract<63:8>(v19568), 0x1)
  t338 = concat(extract<63:8>(v19740), 0x1)
  t339 = (v19668 + v19805)
  t340 = (v19815 - v19805)
  t341 = (v21256 | v17920)
  t342 = (v21263 | v17724)
  t343 = (v21279 * v21281)
  t344 = (v21294 * v21281)
  t345 = (v21307 * v21301)
  t346 = (v21309 + v21283)
  t347 = (v21305 * v21281)
  t348 = (v21321 + v18897)
  t349 = (v21301 * v21277)
  t350 = (v21337 * v21281)
  t351 = (v21325 + v21333)
  t352 = (v21339 + v21333)
  t353 = (v21876 * v21878)
  t354 = concat(0xd70b4c5665e22d, ((v19064 == 1) ? 0x1 : 0x0))
  t355 = concat(0xd70b4c5665e22d, (((v19064 == 1) ? 0x1 : 0x0) & ((v19413 == 1) ? 0x1 : 0x0)))
  t356 = concat(0xd70b4c5665e22d, ((((v19064 == 1) ? 0x1 : 0x0) & ((v19413 == 1) ? 0x1 : 0x0)) & ((v19326 == 1) ? 0x1 : 0x0)))
  t357 = zext<?>(v21966)
  t358 = zext<?>(v21971)
  t359 = (v22072 + v17673)
  t360 = (v22074 * v22082)
  t361 = (v22088 - v22084)
  t362 = (v22098 + v22090)
  t363 = (v22114 - v22112)
  t364 = (v22124 + v22116)
  t365 = (v22084 + v22143)
  t366 = (v22112 + v22143)
  t367 = (v22165 * v22082)
  t368 = (v22082 * v22171)
  t369 = (v22173 + v22155)
  t370 = (v22155 - v22153)
  t371 = (v22185 + v22136)
  t372 = (v22215 + v22207)
  t373 = (v22225 - v22112)
  t374 = (v22257 + v22249)
  t375 = (v22291 + v22283)
  t376 = (v22345 + v22167)
  t377 = (v22367 + v22359)
  t378 = (v22389 + v22381)
  t379 = (v22411 + v22403)
  t380 = (v22433 + v22425)
  t381 = (v22447 + v22171)
  t382 = (v22515 + v22507)
  t383 = (v22517 + v19630)
  t384 = (v22635 ^ v22633)
  t385 = concat(0x0, (((~(v22669) & ~(v22673)) == 1) ? 0x1 : 0x0))
  t386 = (v22679 - v22620)
  t387 = (v22683 - v22637)
  t388 = (v22699 + v22691)
  t389 = (v22701 * v22675)
  t390 = (v22637 + v22620)
  t391 = (v22726 + v22722)
  t392 = (v22876 ^ v22633)
  t393 = (v22906 - v22889)
  t394 = (v22916 + v22908)
  t395 = (v22918 * v22675)
  t396 = (v22889 + v22792)
  t397 = (v22941 + v22937)
  t398 = (v22970 * v22675)
  t399 = (v22995 ^ v22633)
  t400 = (v23014 - v22997)
  t401 = (v23016 + v23006)
  t402 = (v23016 + v22898)
  t403 = (v23502 - v23483)
  t404 = (v23504 * v23512)
  t405 = concat(0x0, (((~(v23531) & ~(v23535)) == 1) ? 0x1 : 0x0))
  t406 = (v23554 & v23550)
  t407 = (0x8 + v23552)
  t408 = (v23574 & v23550)
  t409 = (v23583 >> 0x21)
  t410 = zext<?>(v23611)
  t411 = (v23016 - v23620)
  t412 = (v23622 + v23576)
  t413 = (v23612 << 0x21)
  t414 = (v23630 + v23638)
  t415 = (v23645 - v23483)
  t416 = (v22997 + v23620)
  t417 = (v23661 + v23483)
  t418 = (v23653 - v23514)
  t419 = (v23669 + v23514)
  t420 = (v23677 * v23693)
  t421 = (v23685 + v23695)
  t422 = (v23711 ^ v23527)
  t423 = (v23720 - v23713)
  t424 = (v23722 + v23479)
  t425 = (v23722 + v23489)
  t426 = (v23758 - v23743)
  t427 = (v23713 + v23620)
  t428 = (v23774 + v23743)
  t429 = (v23766 * v23512)
  t430 = (v23782 + v23790)
  t431 = extract<63:56>(v2059)
  t432 = extract<55:48>(v2059)
  t433 = extract<47:40>(v2059)
  t434 = extract<39:32>(v2059)
  t435 = extract<31:24>(v2059)
  t436 = extract<23:16>(v2059)
  t437 = extract<15:8>(v2059)
  t438 = extract<63:56>(v2050)
  t439 = extract<55:48>(v2050)
  t440 = extract<47:40>(v2050)
  t441 = extract<39:32>(v2050)
  t442 = extract<31:24>(v2050)
  t443 = extract<23:16>(v2050)
  t444 = extract<15:8>(v2050)
  t445 = extract<63:56>(v2056)
  t446 = extract<55:48>(v2056)
  t447 = extract<47:40>(v2056)
  t448 = extract<39:32>(v2056)
  t449 = extract<31:24>(v2056)
  t450 = extract<23:16>(v2056)
  t451 = extract<15:8>(v2056)
  t452 = extract<63:56>(v2048)
  t453 = extract<55:48>(v2048)
  t454 = extract<47:40>(v2048)
  t455 = extract<39:32>(v2048)
  t456 = extract<31:24>(v2048)
  t457 = extract<23:16>(v2048)
  t458 = extract<15:8>(v2048)
  t459 = extract<63:56>(v2049)
  t460 = extract<55:48>(v2049)
  t461 = extract<47:40>(v2049)
  t462 = extract<39:32>(v2049)
  t463 = extract<31:24>(v2049)
  t464 = extract<23:16>(v2049)
  t465 = extract<15:8>(v2049)
  t466 = extract<63:56>(v2055)
  t467 = extract<55:48>(v2055)
  t468 = extract<47:40>(v2055)
  t469 = extract<39:32>(v2055)
  t470 = extract<31:24>(v2055)
  t471 = extract<23:16>(v2055)
  t472 = extract<15:8>(v2055)
  t473 = extract<63:56>(v2054)
  t474 = extract<55:48>(v2054)
  t475 = extract<47:40>(v2054)
  t476 = extract<39:32>(v2054)
  t477 = extract<31:24>(v2054)
  t478 = extract<23:16>(v2054)
  t479 = extract<15:8>(v2054)
  t480 = extract<63:56>(v2051)
  t481 = extract<55:48>(v2051)
  t482 = extract<47:40>(v2051)
  t483 = extract<39:32>(v2051)
  t484 = extract<31:24>(v2051)
  t485 = extract<23:16>(v2051)
  t486 = extract<15:8>(v2051)
  t487 = extract<63:56>(v2247)
  t488 = extract<55:48>(v2247)
  t489 = extract<47:40>(v2247)
  t490 = extract<39:32>(v2247)
  t491 = extract<31:24>(v2247)
  t492 = extract<23:16>(v2247)
  t493 = extract<15:8>(v2247)
  t494 = extract<63:56>(v2058)
  t495 = extract<55:48>(v2058)
  t496 = extract<47:40>(v2058)
  t497 = extract<39:32>(v2058)
  t498 = extract<31:24>(v2058)
  t499 = extract<23:16>(v2058)
  t500 = extract<15:8>(v2058)
  t501 = extract<63:56>(v2053)
  t502 = extract<55:48>(v2053)
  t503 = extract<47:40>(v2053)
  t504 = extract<39:32>(v2053)
  t505 = extract<31:24>(v2053)
  t506 = extract<23:16>(v2053)
  t507 = extract<15:8>(v2053)
  t508 = extract<63:56>(v2057)
  t509 = extract<55:48>(v2057)
  t510 = extract<47:40>(v2057)
  t511 = extract<39:32>(v2057)
  t512 = extract<31:24>(v2057)
  t513 = extract<23:16>(v2057)
  t514 = extract<15:8>(v2057)
  t515 = extract<63:56>(v2805)
  t516 = extract<55:48>(v2805)
  t517 = extract<47:40>(v2805)
  t518 = extract<39:32>(v2805)
  t519 = extract<31:24>(v2805)
  t520 = extract<23:16>(v2805)
  t521 = extract<15:8>(v2805)
  t522 = extract<63:56>(v2818)
  t523 = extract<55:48>(v2818)
  t524 = extract<47:40>(v2818)
  t525 = extract<39:32>(v2818)
  t526 = extract<31:24>(v2818)
  t527 = extract<23:16>(v2818)
  t528 = extract<15:8>(v2818)
  t529 = extract<63:56>(v2940)
  t530 = extract<55:48>(v2940)
  t531 = extract<47:40>(v2940)
  t532 = extract<39:32>(v2940)
  t533 = extract<31:24>(v2940)
  t534 = extract<23:16>(v2940)
  t535 = extract<15:8>(v2940)
  t536 = extract<63:56>(v2966)
  t537 = extract<55:48>(v2966)
  t538 = extract<47:40>(v2966)
  t539 = extract<39:32>(v2966)
  t540 = extract<31:24>(v2966)
  t541 = extract<23:16>(v2966)
  t542 = extract<15:8>(v2966)
  t543 = extract<63:56>(v2979)
  t544 = extract<55:48>(v2979)
  t545 = extract<47:40>(v2979)
  t546 = extract<39:32>(v2979)
  t547 = extract<31:24>(v2979)
  t548 = extract<23:16>(v2979)
  t549 = extract<15:8>(v2979)
  t550 = extract<63:56>(v3005)
  t551 = extract<55:48>(v3005)
  t552 = extract<47:40>(v3005)
  t553 = extract<39:32>(v3005)
  t554 = extract<31:24>(v3005)
  t555 = extract<23:16>(v3005)
  t556 = extract<15:8>(v3005)
  t557 = extract<63:56>(v3018)
  t558 = extract<55:48>(v3018)
  t559 = extract<47:40>(v3018)
  t560 = extract<39:32>(v3018)
  t561 = extract<31:24>(v3018)
  t562 = extract<23:16>(v3018)
  t563 = extract<15:8>(v3018)
  t564 = extract<63:56>(v3426)
  t565 = extract<55:48>(v3426)
  t566 = extract<47:40>(v3426)
  t567 = extract<39:32>(v3426)
  t568 = extract<31:24>(v3426)
  t569 = extract<23:16>(v3426)
  t570 = extract<15:8>(v3426)
  t571 = extract<63:56>(v3445)
  t572 = extract<55:48>(v3445)
  t573 = extract<47:40>(v3445)
  t574 = extract<39:32>(v3445)
  t575 = extract<31:24>(v3445)
  t576 = extract<23:16>(v3445)
  t577 = extract<15:8>(v3445)
  t578 = extract<63:56>(v8314)
  t579 = extract<55:48>(v8314)
  t580 = extract<47:40>(v8314)
  t581 = extract<39:32>(v8314)
  t582 = extract<31:24>(v8314)
  t583 = extract<23:16>(v8314)
  t584 = extract<15:8>(v8314)
  t585 = extract<63:56>(v8674)
  t586 = extract<55:48>(v8674)
  t587 = extract<47:40>(v8674)
  t588 = extract<39:32>(v8674)
  t589 = extract<31:24>(v8674)
  t590 = extract<23:16>(v8674)
  t591 = extract<15:8>(v8674)
  t592 = extract<63:56>(v8838)
  t593 = extract<55:48>(v8838)
  t594 = extract<47:40>(v8838)
  t595 = extract<39:32>(v8838)
  t596 = extract<31:24>(v8838)
  t597 = extract<23:16>(v8838)
  t598 = extract<15:8>(v8838)
  t599 = extract<63:56>(v9024)
  t600 = extract<55:48>(v9024)
  t601 = extract<47:40>(v9024)
  t602 = extract<39:32>(v9024)
  t603 = extract<31:24>(v9024)
  t604 = extract<23:16>(v9024)
  t605 = extract<15:8>(v9024)
  t606 = extract<63:56>(v9095)
  t607 = extract<55:48>(v9095)
  t608 = extract<47:40>(v9095)
  t609 = extract<39:32>(v9095)
  t610 = extract<31:24>(v9095)
  t611 = extract<23:16>(v9095)
  t612 = extract<15:8>(v9095)
  t613 = extract<63:56>(v9148)
  t614 = extract<55:48>(v9148)
  t615 = extract<47:40>(v9148)
  t616 = extract<39:32>(v9148)
  t617 = extract<31:24>(v9148)
  t618 = extract<23:16>(v9148)
  t619 = extract<15:8>(v9148)
  t620 = extract<63:56>(v9256)
  t621 = extract<55:48>(v9256)
  t622 = extract<47:40>(v9256)
  t623 = extract<39:32>(v9256)
  t624 = extract<31:24>(v9256)
  t625 = extract<23:16>(v9256)
  t626 = extract<15:8>(v9256)
  t627 = extract<63:56>(v9450)
  t628 = extract<55:48>(v9450)
  t629 = extract<47:40>(v9450)
  t630 = extract<39:32>(v9450)
  t631 = extract<31:24>(v9450)
  t632 = extract<23:16>(v9450)
  t633 = extract<15:8>(v9450)
  t634 = extract<63:56>(v10598)
  t635 = extract<55:48>(v10598)
  t636 = extract<47:40>(v10598)
  t637 = extract<39:32>(v10598)
  t638 = extract<31:24>(v10598)
  t639 = extract<23:16>(v10598)
  t640 = extract<15:8>(v10598)
  t641 = extract<63:56>(v10627)
  t642 = extract<55:48>(v10627)
  t643 = extract<47:40>(v10627)
  t644 = extract<39:32>(v10627)
  t645 = extract<31:24>(v10627)
  t646 = extract<23:16>(v10627)
  t647 = extract<15:8>(v10627)
  t648 = (v10655 - v10646)
  t649 = (extract<31:0>(v10662) + zext<?>(v10671))
  t650 = extract<63:56>(v10824)
  t651 = extract<55:48>(v10824)
  t652 = extract<47:40>(v10824)
  t653 = extract<39:32>(v10824)
  t654 = extract<31:24>(v10824)
  t655 = extract<23:16>(v10824)
  t656 = extract<15:8>(v10824)
  t657 = extract<63:56>(v10933)
  t658 = extract<55:48>(v10933)
  t659 = extract<47:40>(v10933)
  t660 = extract<39:32>(v10933)
  t661 = extract<31:24>(v10933)
  t662 = extract<23:16>(v10933)
  t663 = extract<15:8>(v10933)
  t664 = extract<63:56>(v11260)
  t665 = extract<55:48>(v11260)
  t666 = extract<47:40>(v11260)
  t667 = extract<39:32>(v11260)
  t668 = extract<31:24>(v11260)
  t669 = extract<23:16>(v11260)
  t670 = extract<15:8>(v11260)
  t671 = extract<63:56>(v11273)
  t672 = extract<55:48>(v11273)
  t673 = extract<47:40>(v11273)
  t674 = extract<39:32>(v11273)
  t675 = extract<31:24>(v11273)
  t676 = extract<23:16>(v11273)
  t677 = extract<15:8>(v11273)
  t678 = extract<63:56>(v11299)
  t679 = extract<55:48>(v11299)
  t680 = extract<47:40>(v11299)
  t681 = extract<39:32>(v11299)
  t682 = extract<31:24>(v11299)
  t683 = extract<23:16>(v11299)
  t684 = extract<15:8>(v11299)
  t685 = extract<63:56>(v11312)
  t686 = extract<55:48>(v11312)
  t687 = extract<47:40>(v11312)
  t688 = extract<39:32>(v11312)
  t689 = extract<31:24>(v11312)
  t690 = extract<23:16>(v11312)
  t691 = extract<15:8>(v11312)
  t692 = extract<63:56>(v11338)
  t693 = extract<55:48>(v11338)
  t694 = extract<47:40>(v11338)
  t695 = extract<39:32>(v11338)
  t696 = extract<31:24>(v11338)
  t697 = extract<23:16>(v11338)
  t698 = extract<15:8>(v11338)
  t699 = extract<63:56>(v11351)
  t700 = extract<55:48>(v11351)
  t701 = extract<47:40>(v11351)
  t702 = extract<39:32>(v11351)
  t703 = extract<31:24>(v11351)
  t704 = extract<23:16>(v11351)
  t705 = extract<15:8>(v11351)
  t706 = extract<63:56>(v11366)
  t707 = extract<55:48>(v11366)
  t708 = extract<47:40>(v11366)
  t709 = extract<39:32>(v11366)
  t710 = extract<31:24>(v11366)
  t711 = extract<23:16>(v11366)
  t712 = extract<15:8>(v11366)
  t713 = extract<63:56>(v11407)
  t714 = extract<55:48>(v11407)
  t715 = extract<47:40>(v11407)
  t716 = extract<39:32>(v11407)
  t717 = extract<31:24>(v11407)
  t718 = extract<23:16>(v11407)
  t719 = extract<15:8>(v11407)
  t720 = extract<63:56>(v12267)
  t721 = extract<55:48>(v12267)
  t722 = extract<47:40>(v12267)
  t723 = extract<39:32>(v12267)
  t724 = extract<31:24>(v12267)
  t725 = extract<23:16>(v12267)
  t726 = extract<15:8>(v12267)
  t727 = extract<63:56>(v12364)
  t728 = extract<55:48>(v12364)
  t729 = extract<47:40>(v12364)
  t730 = extract<39:32>(v12364)
  t731 = extract<31:24>(v12364)
  t732 = extract<23:16>(v12364)
  t733 = extract<15:8>(v12364)
  t734 = (v12388 - v12395)
  t735 = (extract<31:0>(v12407) & extract<31:0>(v12322))
  t736 = extract<63:56>(v12410)
  t737 = extract<55:48>(v12410)
  t738 = extract<47:40>(v12410)
  t739 = extract<39:32>(v12410)
  t740 = extract<31:24>(v12409)
  t741 = extract<23:16>(v12409)
  t742 = extract<15:8>(v12409)
  t743 = extract<63:56>(v13392)
  t744 = extract<55:48>(v13392)
  t745 = extract<47:40>(v13392)
  t746 = extract<39:32>(v13392)
  t747 = extract<31:24>(v13392)
  t748 = extract<23:16>(v13392)
  t749 = extract<15:8>(v13392)
  t750 = extract<63:56>(v13536)
  t751 = extract<55:48>(v13536)
  t752 = extract<47:40>(v13536)
  t753 = extract<39:32>(v13536)
  t754 = extract<31:24>(v13536)
  t755 = extract<23:16>(v13536)
  t756 = extract<15:8>(v13536)
  t757 = extract<63:56>(v14356)
  t758 = extract<55:48>(v14356)
  t759 = extract<47:40>(v14356)
  t760 = extract<39:32>(v14356)
  t761 = extract<31:24>(v14356)
  t762 = extract<23:16>(v14356)
  t763 = extract<15:8>(v14356)
  t764 = extract<63:56>(v13877)
  t765 = extract<55:48>(v13877)
  t766 = extract<47:40>(v13877)
  t767 = extract<39:32>(v13877)
  t768 = extract<31:24>(v13877)
  t769 = extract<23:16>(v13877)
  t770 = extract<15:8>(v13877)
  t771 = extract<63:56>(v14143)
  t772 = extract<55:48>(v14143)
  t773 = extract<47:40>(v14143)
  t774 = extract<39:32>(v14143)
  t775 = extract<31:24>(v14143)
  t776 = extract<23:16>(v14143)
  t777 = extract<15:8>(v14143)
  t778 = extract<63:56>(v14221)
  t779 = extract<55:48>(v14221)
  t780 = extract<47:40>(v14221)
  t781 = extract<39:32>(v14221)
  t782 = extract<31:24>(v14221)
  t783 = extract<23:16>(v14221)
  t784 = extract<15:8>(v14221)
  t785 = extract<63:56>(v14827)
  t786 = extract<55:48>(v14827)
  t787 = extract<47:40>(v14827)
  t788 = extract<39:32>(v14827)
  t789 = extract<31:24>(v14827)
  t790 = extract<23:16>(v14827)
  t791 = extract<15:8>(v14827)
  t792 = extract<63:56>(v14858)
  t793 = extract<55:48>(v14858)
  t794 = extract<47:40>(v14858)
  t795 = extract<39:32>(v14858)
  t796 = extract<31:24>(v14858)
  t797 = extract<23:16>(v14858)
  t798 = extract<15:8>(v14858)
  t799 = extract<63:56>(v15254)
  t800 = extract<55:48>(v15254)
  t801 = extract<47:40>(v15254)
  t802 = extract<39:32>(v15254)
  t803 = extract<31:24>(v15254)
  t804 = extract<23:16>(v15254)
  t805 = extract<15:8>(v15254)
  t806 = extract<63:56>(v15401)
  t807 = extract<55:48>(v15401)
  t808 = extract<47:40>(v15401)
  t809 = extract<39:32>(v15401)
  t810 = extract<31:24>(v15401)
  t811 = extract<23:16>(v15401)
  t812 = extract<15:8>(v15401)
  t813 = extract<63:56>(v15435)
  t814 = extract<55:48>(v15435)
  t815 = extract<47:40>(v15435)
  t816 = extract<39:32>(v15435)
  t817 = extract<31:24>(v15435)
  t818 = extract<23:16>(v15435)
  t819 = extract<15:8>(v15435)
  t820 = extract<63:56>(v15423)
  t821 = extract<55:48>(v15423)
  t822 = extract<47:40>(v15423)
  t823 = extract<39:32>(v15423)
  t824 = extract<31:24>(v15423)
  t825 = extract<23:16>(v15423)
  t826 = extract<15:8>(v15423)
  t827 = extract<63:56>(v15427)
  t828 = extract<55:48>(v15427)
  t829 = extract<47:40>(v15427)
  t830 = extract<39:32>(v15427)
  t831 = extract<31:24>(v15427)
  t832 = extract<23:16>(v15427)
  t833 = extract<15:8>(v15427)
  t834 = extract<63:56>(v15761)
  t835 = extract<55:48>(v15761)
  t836 = extract<47:40>(v15761)
  t837 = extract<39:32>(v15761)
  t838 = extract<31:24>(v15761)
  t839 = extract<23:16>(v15761)
  t840 = extract<15:8>(v15761)
  t841 = extract<63:56>(v15443)
  t842 = extract<55:48>(v15443)
  t843 = extract<47:40>(v15443)
  t844 = extract<39:32>(v15443)
  t845 = extract<31:24>(v15443)
  t846 = extract<23:16>(v15443)
  t847 = extract<15:8>(v15443)
  t848 = extract<63:56>(v15447)
  t849 = extract<55:48>(v15447)
  t850 = extract<47:40>(v15447)
  t851 = extract<39:32>(v15447)
  t852 = extract<31:24>(v15447)
  t853 = extract<23:16>(v15447)
  t854 = extract<15:8>(v15447)
  t855 = extract<63:56>(v15457)
  t856 = extract<55:48>(v15457)
  t857 = extract<47:40>(v15457)
  t858 = extract<39:32>(v15457)
  t859 = extract<31:24>(v15457)
  t860 = extract<23:16>(v15457)
  t861 = extract<15:8>(v15457)
  t862 = extract<63:56>(v16609)
  t863 = extract<55:48>(v16609)
  t864 = extract<47:40>(v16609)
  t865 = extract<39:32>(v16609)
  t866 = extract<31:24>(v16609)
  t867 = extract<23:16>(v16609)
  t868 = extract<15:8>(v16609)
  t869 = extract<63:56>(v16669)
  t870 = extract<55:48>(v16669)
  t871 = extract<47:40>(v16669)
  t872 = extract<39:32>(v16669)
  t873 = extract<31:24>(v16669)
  t874 = extract<23:16>(v16669)
  t875 = extract<15:8>(v16669)
  t876 = extract<63:56>(v16715)
  t877 = extract<55:48>(v16715)
  t878 = extract<47:40>(v16715)
  t879 = extract<39:32>(v16715)
  t880 = extract<31:24>(v16715)
  t881 = extract<23:16>(v16715)
  t882 = extract<15:8>(v16715)
  t883 = extract<63:56>(v16850)
  t884 = extract<55:48>(v16850)
  t885 = extract<47:40>(v16850)
  t886 = extract<39:32>(v16850)
  t887 = extract<31:24>(v16850)
  t888 = extract<23:16>(v16850)
  t889 = extract<15:8>(v16850)
  t890 = extract<63:56>(v16565)
  t891 = extract<55:48>(v16565)
  t892 = extract<47:40>(v16565)
  t893 = extract<39:32>(v16565)
  t894 = extract<31:24>(v16565)
  t895 = extract<23:16>(v16565)
  t896 = extract<15:8>(v16565)
  t897 = extract<63:56>(v16921)
  t898 = extract<55:48>(v16921)
  t899 = extract<47:40>(v16921)
  t900 = extract<39:32>(v16921)
  t901 = extract<31:24>(v16921)
  t902 = extract<23:16>(v16921)
  t903 = extract<15:8>(v16921)
  t904 = extract<63:56>(v16981)
  t905 = extract<55:48>(v16981)
  t906 = extract<47:40>(v16981)
  t907 = extract<39:32>(v16981)
  t908 = extract<31:24>(v16981)
  t909 = extract<23:16>(v16981)
  t910 = extract<15:8>(v16981)
  t911 = extract<63:56>(v17039)
  t912 = extract<55:48>(v17039)
  t913 = extract<47:40>(v17039)
  t914 = extract<39:32>(v17039)
  t915 = extract<31:24>(v17039)
  t916 = extract<23:16>(v17039)
  t917 = extract<15:8>(v17039)
  t918 = extract<63:56>(v16806)
  t919 = extract<55:48>(v16806)
  t920 = extract<47:40>(v16806)
  t921 = extract<39:32>(v16806)
  t922 = extract<31:24>(v16806)
  t923 = extract<23:16>(v16806)
  t924 = extract<15:8>(v16806)
  t925 = extract<63:56>(v17110)
  t926 = extract<55:48>(v17110)
  t927 = extract<47:40>(v17110)
  t928 = extract<39:32>(v17110)
  t929 = extract<31:24>(v17110)
  t930 = extract<23:16>(v17110)
  t931 = extract<15:8>(v17110)
  t932 = extract<63:56>(v17627)
  t933 = extract<55:48>(v17627)
  t934 = extract<47:40>(v17627)
  t935 = extract<39:32>(v17627)
  t936 = extract<31:24>(v17627)
  t937 = extract<23:16>(v17627)
  t938 = extract<15:8>(v17627)
  t939 = extract<63:56>(v17652)
  t940 = extract<55:48>(v17652)
  t941 = extract<47:40>(v17652)
  t942 = extract<39:32>(v17652)
  t943 = extract<31:24>(v17652)
  t944 = extract<23:16>(v17652)
  t945 = extract<15:8>(v17652)
  t946 = extract<63:56>(v17673)
  t947 = extract<55:48>(v17673)
  t948 = extract<47:40>(v17673)
  t949 = extract<39:32>(v17673)
  t950 = extract<31:24>(v17673)
  t951 = extract<23:16>(v17673)
  t952 = extract<15:8>(v17673)
  t953 = (v17889 - v17896)
  t954 = (extract<31:0>(v17935) & extract<31:0>(v17838))
  t955 = extract<63:56>(v17978)
  t956 = extract<55:48>(v17978)
  t957 = extract<47:40>(v17978)
  t958 = extract<39:32>(v17978)
  t959 = extract<31:24>(v17977)
  t960 = extract<23:16>(v17977)
  t961 = extract<15:8>(v17977)
  t962 = (v19049 - v19056)
  t963 = ((v19064 == 1) ? 0x1 : 0x0)
  t964 = extract<63:56>(v19216)
  t965 = extract<55:48>(v19216)
  t966 = extract<47:40>(v19216)
  t967 = extract<39:32>(v19216)
  t968 = extract<31:24>(v19216)
  t969 = extract<23:16>(v19216)
  t970 = extract<15:8>(v19216)
  t971 = (v19311 - v19318)
  t972 = (v19398 - v19405)
  t973 = extract<63:56>(v18897)
  t974 = extract<55:48>(v18897)
  t975 = extract<47:40>(v18897)
  t976 = extract<39:32>(v18897)
  t977 = extract<31:24>(v18897)
  t978 = extract<23:16>(v18897)
  t979 = extract<15:8>(v18897)
  t980 = extract<63:56>(v19498)
  t981 = extract<55:48>(v19498)
  t982 = extract<47:40>(v19498)
  t983 = extract<39:32>(v19498)
  t984 = extract<31:24>(v19498)
  t985 = extract<23:16>(v19498)
  t986 = extract<15:8>(v19498)
  t987 = ((((v19326 == 1) ? 0x1 : 0x0) & ((v19064 == 1) ? 0x1 : 0x0)) & ((v19413 == 1) ? 0x1 : 0x0))
  t988 = zext<?>(v19602)
  t989 = extract<63:56>(v19630)
  t990 = extract<55:48>(v19630)
  t991 = extract<47:40>(v19630)
  t992 = extract<39:32>(v19630)
  t993 = extract<31:24>(v19630)
  t994 = extract<23:16>(v19630)
  t995 = extract<15:8>(v19630)
  t996 = extract<63:56>(v19843)
  t997 = extract<55:48>(v19843)
  t998 = extract<47:40>(v19843)
  t999 = extract<39:32>(v19843)
  t1000 = extract<31:24>(v19843)
  t1001 = extract<23:16>(v19843)
  t1002 = extract<15:8>(v19843)
  t1003 = extract<63:56>(v21523)
  t1004 = extract<55:48>(v21523)
  t1005 = extract<47:40>(v21523)
  t1006 = extract<39:32>(v21523)
  t1007 = extract<31:24>(v21523)
  t1008 = extract<23:16>(v21523)
  t1009 = extract<15:8>(v21523)
  t1010 = extract<63:56>(v21625)
  t1011 = extract<55:48>(v21625)
  t1012 = extract<47:40>(v21625)
  t1013 = extract<39:32>(v21625)
  t1014 = extract<31:24>(v21625)
  t1015 = extract<23:16>(v21625)
  t1016 = extract<15:8>(v21625)
  t1017 = extract<63:56>(v21638)
  t1018 = extract<55:48>(v21638)
  t1019 = extract<47:40>(v21638)
  t1020 = extract<39:32>(v21638)
  t1021 = extract<31:24>(v21638)
  t1022 = extract<23:16>(v21638)
  t1023 = extract<15:8>(v21638)
  t1024 = extract<63:56>(v21383)
  t1025 = extract<55:48>(v21383)
  t1026 = extract<47:40>(v21383)
  t1027 = extract<39:32>(v21383)
  t1028 = extract<31:24>(v21383)
  t1029 = extract<23:16>(v21383)
  t1030 = extract<15:8>(v21383)
  t1031 = extract<63:56>(v21888)
  t1032 = extract<55:48>(v21888)
  t1033 = extract<47:40>(v21888)
  t1034 = extract<39:32>(v21888)
  t1035 = extract<31:24>(v21888)
  t1036 = extract<23:16>(v21888)
  t1037 = extract<15:8>(v21888)
  t1038 = ((((v19064 == 1) ? 0x1 : 0x0) & ((v19413 == 1) ? 0x1 : 0x0)) & ((v19326 == 1) ? 0x1 : 0x0))
  t1039 = zext<?>(v21965)
  t1040 = (v21966 | 0x7ceab111)
  t1041 = extract<63:56>(v22305)
  t1042 = extract<55:48>(v22305)
  t1043 = extract<47:40>(v22305)
  t1044 = extract<39:32>(v22305)
  t1045 = extract<31:24>(v22305)
  t1046 = extract<23:16>(v22305)
  t1047 = extract<15:8>(v22305)
  t1048 = extract<63:56>(v22541)
  t1049 = extract<55:48>(v22541)
  t1050 = extract<47:40>(v22541)
  t1051 = extract<39:32>(v22541)
  t1052 = extract<31:24>(v22541)
  t1053 = extract<23:16>(v22541)
  t1054 = extract<15:8>(v22541)
  t1055 = extract<63:56>(v22568)
  t1056 = extract<55:48>(v22568)
  t1057 = extract<47:40>(v22568)
  t1058 = extract<39:32>(v22568)
  t1059 = extract<31:24>(v22568)
  t1060 = extract<23:16>(v22568)
  t1061 = extract<15:8>(v22568)
  t1062 = extract<63:56>(v22581)
  t1063 = extract<55:48>(v22581)
  t1064 = extract<47:40>(v22581)
  t1065 = extract<39:32>(v22581)
  t1066 = extract<31:24>(v22581)
  t1067 = extract<23:16>(v22581)
  t1068 = extract<15:8>(v22581)
  t1069 = extract<63:56>(v22594)
  t1070 = extract<55:48>(v22594)
  t1071 = extract<47:40>(v22594)
  t1072 = extract<39:32>(v22594)
  t1073 = extract<31:24>(v22594)
  t1074 = extract<23:16>(v22594)
  t1075 = extract<15:8>(v22594)
  t1076 = extract<63:56>(v22620)
  t1077 = extract<55:48>(v22620)
  t1078 = extract<47:40>(v22620)
  t1079 = extract<39:32>(v22620)
  t1080 = extract<31:24>(v22620)
  t1081 = extract<23:16>(v22620)
  t1082 = extract<15:8>(v22620)
  t1083 = (v22633 - v22644)
  t1084 = (v22633 - v22658)
  t1085 = extract<63:56>(v22766)
  t1086 = extract<55:48>(v22766)
  t1087 = extract<47:40>(v22766)
  t1088 = extract<39:32>(v22766)
  t1089 = extract<31:24>(v22766)
  t1090 = extract<23:16>(v22766)
  t1091 = extract<15:8>(v22766)
  t1092 = extract<63:56>(v22779)
  t1093 = extract<55:48>(v22779)
  t1094 = extract<47:40>(v22779)
  t1095 = extract<39:32>(v22779)
  t1096 = extract<31:24>(v22779)
  t1097 = extract<23:16>(v22779)
  t1098 = extract<15:8>(v22779)
  t1099 = extract<63:56>(v22820)
  t1100 = extract<55:48>(v22820)
  t1101 = extract<47:40>(v22820)
  t1102 = extract<39:32>(v22820)
  t1103 = extract<31:24>(v22820)
  t1104 = extract<23:16>(v22820)
  t1105 = extract<15:8>(v22820)
  t1106 = extract<63:56>(v22833)
  t1107 = extract<55:48>(v22833)
  t1108 = extract<47:40>(v22833)
  t1109 = extract<39:32>(v22833)
  t1110 = extract<31:24>(v22833)
  t1111 = extract<23:16>(v22833)
  t1112 = extract<15:8>(v22833)
  t1113 = extract<63:56>(v22633)
  t1114 = extract<55:48>(v22633)
  t1115 = extract<47:40>(v22633)
  t1116 = extract<39:32>(v22633)
  t1117 = extract<31:24>(v22633)
  t1118 = extract<23:16>(v22633)
  t1119 = extract<15:8>(v22633)
  t1120 = (v23527 - v23518)
  t1121 = extract<63:56>(v23556)
  t1122 = extract<55:48>(v23556)
  t1123 = extract<47:40>(v23556)
  t1124 = extract<39:32>(v23556)
  t1125 = extract<31:24>(v23556)
  t1126 = extract<23:16>(v23556)
  t1127 = extract<15:8>(v23556)
  t1128 = extract<63:56>(v23585)
  t1129 = extract<55:48>(v23585)
  t1130 = extract<47:40>(v23585)
  t1131 = extract<39:32>(v23585)
  t1132 = extract<31:24>(v23585)
  t1133 = extract<23:16>(v23585)
  t1134 = extract<15:8>(v23585)
  t1135 = (v23576 - v23556)
  t1136 = (extract<31:0>(v23585) + zext<?>(v23605))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e1f9fb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ae1b1e: mov rbp, rsp
    rbp = v2770;

    // 0x180ae1b28: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ae1b33: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180ae1b3f: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180ae1b4b: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180ae1b50: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180ae1b58: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180ae1b80: mov r10, rsi
    r10 = v2863;

    // 0x180ae1b8a: mov rsi, rax
    rsi = v2867;

    // 0x180ae1b90: mov rdx, rsi
    rdx = v2871;

    // 0x180ae1b93: mov rbx, rsi
    rbx = v2871;

    // 0x180ae1ba6: imul rsi, r10
    rsi = v2893;

    // 0x180ae1bca: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180ae1be8: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180ae1bf7: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180ae1c15: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180ae1c24: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180ae1c33: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180ae1c6c: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x180ae1c74: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x180ae1c97: mov rdx, rbx
    rdx = v2881;

    // 0x180ae1caa: imul rsi, r10
    rsi = v3121;

    // 0x180ae1ce9: mov rdx, rbx
    rdx = v2881;

    // 0x180ae1cfc: imul rsi, r10
    rsi = v3202;

    // 0x180ae1d3b: mov rdx, rbx
    rdx = v2881;

    // 0x180ae1d4e: imul rsi, r10
    rsi = v3283;

    // 0x180ae1d8d: mov rsi, rbx
    rsi = v2881;

    // 0x180ae1d90: mov r15, rbx
    r15 = v2881;

    // 0x180ae1dcf: add r11, rsi
    r11 = t1;

    // 0x180ae1dd9: add rdi, rsi
    rdi = t2;

    // 0x180ae1de3: imul rdx, r10
    rdx = v3377;

    // 0x180ae1dfa: mov r11, rdi
    r11 = v3485;

    // 0x180ae1e2e: add rcx, rdi
    rcx = v3532;

    // 0x180ae1e3b: mov rdi, qword ptr [rdx + rcx]
    rdi = v3322;

    // 0x180ae1e53: mov rdx, r15
    rdx = v3354;

    // 0x180ae1e6d: imul rsi, r10
    rsi = v3599;

    // 0x180ae1ea5: imul rdx, r10
    rdx = v3678;

    // 0x180ae1ebc: mov r10, rsi
    r10 = v3707;

    // 0x180ae1ec3: mov rax, r14
    rax = v2833;

    // 0x180ae1f0e: sub rsi, rdi
    rsi = v3818;

    // 0x180ae1f24: add rcx, rdi
    rcx = v3852;

    // 0x180ae1f2b: add rcx, rax
    rcx = v3860;

    // 0x180ae1f38: mov r8, qword ptr [rax + rcx]
    r8 = v3565;

    // 0x180ae1f3c: mov rax, r8
    rax = v3882;

    // 0x180ae1f5e: mov rdi, rax
    rdi = v3910;

    // 0x180ae1f61: mov rcx, rdx
    rcx = v3911;

    // 0x180ae1f7d: mov rax, r8
    rax = v3929;

    // 0x180ae1fc1: mov rdx, rax
    rdx = v3940;

    // 0x180ae1fce: mov r13, r8
    r13 = v4037;

    // 0x180ae1fea: mov rcx, rdx
    rcx = v4021;

    // 0x180ae1fed: mov rsi, rdx
    rsi = v4021;

    // 0x180ae2016: mov r8, rsi
    r8 = v4094;

    // 0x180ae2031: mov rdi, r8
    rdi = v4169;

    // 0x180ae2034: mov r12, r8
    r12 = v4169;

    // 0x180ae2060: mov r8, rsi
    r8 = v4180;

    // 0x180ae2092: mov r8, r12
    r8 = v4217;

    // 0x180ae20ff: mov rsi, r14
    rsi = v4540;

    // 0x180ae2109: mov rcx, rsi
    rcx = v4558;

    // 0x180ae2110: mov rax, rsi
    rax = v4558;

    // 0x180ae2127: mov rbx, r14
    rbx = v4540;

    // 0x180ae212a: mov r9, r14
    r9 = v4540;

    // 0x180ae2134: mov rcx, rbx
    rcx = v4607;

    // 0x180ae213b: mov r14, rbx
    r14 = v4607;

    // 0x180ae215d: mov rsi, r9
    rsi = v4598;

    // 0x180ae2160: mov r12, r9
    r12 = v4598;

    // 0x180ae216e: mov rcx, rsi
    rcx = v4682;

    // 0x180ae2175: mov rbx, rsi
    rbx = v4682;

    // 0x180ae218c: mov r9, rcx
    r9 = v4713;

    // 0x180ae21cb: mov rsi, r12
    rsi = v4662;

    // 0x180ae21d5: mov rcx, rsi
    rcx = v4807;

    // 0x180ae21dc: mov rbx, rsi
    rbx = v4807;

    // 0x180ae2212: mov rax, qword ptr [rbp - 0x20]
    rax = v3990;

    // 0x180ae2221: sub r15, rax
    r15 = v4910;

    // 0x180ae2224: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3970;

    // 0x180ae222c: add rcx, rax
    rcx = v4928;

    // 0x180ae222f: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2865;

    // 0x180ae2236: imul r15, r9
    r15 = v4918;

    // 0x180ae2241: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4180;

    // 0x180ae224a: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4169;

    // 0x180ae225a: mov r12, rsi
    r12 = v4969;

    // 0x180ae2261: mov rax, r10
    rax = v4973;

    // 0x180ae2277: mov r15, qword ptr [rbp - 0x78]
    r15 = v4301;

    // 0x180ae229f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4037;

    // 0x180ae22ad: mov rdi, r12
    rdi = v4992;

    // 0x180ae2364: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2835;

    // 0x180ae237b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3990;

    // 0x180ae238a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4878;

    // 0x180ae2392: sub rax, rsi
    rax = v5435;

    // 0x180ae2395: add rcx, rsi
    rcx = v5443;

    // 0x180ae2398: imul rax, r9
    rax = v5457;

    // 0x180ae23a3: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2992;

    // 0x180ae23d6: mov rax, rdi
    rax = v5496;

    // 0x180ae23e7: mov rsi, rdi
    rsi = v5496;

    // 0x180ae23ea: mov r9, rdi
    r9 = v5496;

    // 0x180ae2421: mov r10, r9
    r10 = v5582;

    // 0x180ae2424: mov r8, r9
    r8 = v5582;

    // 0x180ae2480: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4598;

    // 0x180ae248b: mov rcx, rsi
    rcx = v5850;

    // 0x180ae2492: mov rdi, rsi
    rdi = v5850;

    // 0x180ae24a6: mov r11, rdi
    r11 = v5890;

    // 0x180ae24ba: mov r10, qword ptr [rbp - 0x48]
    r10 = v3031;

    // 0x180ae24be: mov rsi, r10
    rsi = v5912;

    // 0x180ae24c1: xor rsi, rax
    rsi = v5910;

    // 0x180ae24c8: mov rcx, rsi
    rcx = v5923;

    // 0x180ae24cf: mov rdi, rsi
    rdi = v5923;

    // 0x180ae24e6: mov r9, r10
    r9 = v5912;

    // 0x180ae24e9: mov r13, r10
    r13 = v5912;

    // 0x180ae24ec: xor r9, r8
    r9 = v5959;

    // 0x180ae24f3: mov rcx, r9
    rcx = v5972;

    // 0x180ae24fa: mov rsi, r9
    rsi = v5972;

    // 0x180ae2520: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2865;

    // 0x180ae2538: sub rax, r8
    rax = v6050;

    // 0x180ae253b: imul rax, r15
    rax = v6052;

    // 0x180ae2561: mov r9, r10
    r9 = v5912;

    // 0x180ae2564: xor r9, rdi
    r9 = v6097;

    // 0x180ae256b: mov rcx, r9
    rcx = v6108;

    // 0x180ae2572: mov r10, r9
    r10 = v6108;

    // 0x180ae25a7: mov r10, r13
    r10 = v5963;

    // 0x180ae25aa: xor r10, r9
    r10 = v6185;

    // 0x180ae25b1: mov rcx, r10
    rcx = v6196;

    // 0x180ae25b8: mov r11, r10
    r11 = v6196;

    // 0x180ae25fc: mov r10, r13
    r10 = v5963;

    // 0x180ae25ff: xor r10, r9
    r10 = v6289;

    // 0x180ae2606: mov rcx, r10
    rcx = v6300;

    // 0x180ae260d: mov rdi, r10
    rdi = v6300;

    // 0x180ae2628: add rax, r8
    rax = v6060;

    // 0x180ae262b: mov rcx, rdi
    rcx = v6340;

    // 0x180ae263e: mov rdi, rdx
    rdi = v6378;

    // 0x180ae264b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3882;

    // 0x180ae2652: mov r9, rdx
    r9 = v6390;

    // 0x180ae265c: mov rcx, r9
    rcx = v6401;

    // 0x180ae2663: mov rsi, r9
    rsi = v6401;

    // 0x180ae2677: mov r11, rdx
    r11 = v6390;

    // 0x180ae2681: mov rcx, r11
    rcx = v6441;

    // 0x180ae2688: mov r14, r11
    r14 = v6441;

    // 0x180ae26ba: mov r10, rdx
    r10 = v6390;

    // 0x180ae26c4: mov rcx, r10
    rcx = v6519;

    // 0x180ae26cb: mov r11, r10
    r11 = v6519;

    // 0x180ae26f6: mov r11, rdx
    r11 = v6390;

    // 0x180ae2700: mov rcx, r11
    rcx = v6586;

    // 0x180ae2707: mov r14, r11
    r14 = v6586;

    // 0x180ae2735: mov r10, rdi
    r10 = v6386;

    // 0x180ae274f: mov r9, rdx
    r9 = v6390;

    // 0x180ae2759: mov rcx, r9
    rcx = v6702;

    // 0x180ae2760: mov rsi, r9
    rsi = v6702;

    // 0x180ae276a: add r10, rax
    r10 = v6358;

    // 0x180ae276d: mov r11, r10
    r11 = v6731;

    // 0x180ae2781: mov r9, rdx
    r9 = v6390;

    // 0x180ae278b: mov rcx, r9
    rcx = v6763;

    // 0x180ae2792: mov rax, r9
    rax = v6763;

    // 0x180ae27b0: mov r9, rdx
    r9 = v6390;

    // 0x180ae27ba: mov rcx, r9
    rcx = v6821;

    // 0x180ae27c1: mov r10, r9
    r10 = v6821;

    // 0x180ae27fc: mov r14, r11
    r14 = v6739;

    // 0x180ae27ff: mov r11, qword ptr [rbp - 0x38]
    r11 = v3707;

    // 0x180ae280e: mov r15, rax
    r15 = v6918;

    // 0x180ae2821: mov r9, rdx
    r9 = v6390;

    // 0x180ae282b: mov rcx, r9
    rcx = v6944;

    // 0x180ae2832: mov r10, r9
    r10 = v6944;

    // 0x180ae2843: mov r8, r11
    r8 = v6898;

    // 0x180ae2868: mov rax, rdi
    rax = v7016;

    // 0x180ae2880: mov rcx, rdx
    rcx = v7045;

    // 0x180ae2887: mov rdi, rdx
    rdi = v7045;

    // 0x180ae28a2: mov rcx, rdi
    rcx = v7085;

    // 0x180ae28a8: mov r12, r14
    r12 = v6896;

    // 0x180ae28b2: sub rcx, r15
    rcx = v7105;

    // 0x180ae28d0: mov r8, r13
    r8 = v5963;

    // 0x180ae28d3: xor r8, r10
    r8 = v7155;

    // 0x180ae28da: mov rcx, r8
    rcx = v7166;

    // 0x180ae28e1: mov r9, r8
    r9 = v7166;

    // 0x180ae28f8: mov rbx, r13
    rbx = v5963;

    // 0x180ae28fb: xor rbx, r11
    rbx = v7202;

    // 0x180ae2902: mov rcx, rbx
    rcx = v7213;

    // 0x180ae2909: mov r8, rbx
    r8 = v7213;

    // 0x180ae2942: mov r10, r13
    r10 = v5963;

    // 0x180ae2945: xor r10, r9
    r10 = v7284;

    // 0x180ae294c: mov rcx, r10
    rcx = v7295;

    // 0x180ae2953: mov r11, r10
    r11 = v7295;

    // 0x180ae2984: mov r10, r13
    r10 = v5963;

    // 0x180ae2987: xor r10, r9
    r10 = v7358;

    // 0x180ae298e: mov rcx, r10
    rcx = v7369;

    // 0x180ae2995: mov r11, r10
    r11 = v7369;

    // 0x180ae29c8: mov r13, qword ptr [rbp - 0x88]
    r13 = v3565;

    // 0x180ae29cf: mov r10, r13
    r10 = v7441;

    // 0x180ae29d9: mov rcx, r10
    rcx = v7452;

    // 0x180ae29e0: mov r9, r10
    r9 = v7452;

    // 0x180ae29fb: mov r11, r13
    r11 = v7441;

    // 0x180ae2a05: mov rcx, r11
    rcx = v7503;

    // 0x180ae2a0c: mov r10, r11
    r10 = v7503;

    // 0x180ae2a22: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3487;

    // 0x180ae2a34: add rdi, r12
    rdi = v7113;

    // 0x180ae2a5d: mov r12, rdx
    r12 = v7620;

    // 0x180ae2a71: mov r11, r13
    r11 = v7441;

    // 0x180ae2a7b: mov rcx, r11
    rcx = v7646;

    // 0x180ae2a82: mov rbx, r11
    rbx = v7646;

    // 0x180ae2a96: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4950;

    // 0x180ae2a9a: mov r15, qword ptr [rbp - 0x68]
    r15 = v5385;

    // 0x180ae2acb: mov r11, r13
    r11 = v7441;

    // 0x180ae2ad5: mov rcx, r11
    rcx = v7737;

    // 0x180ae2adc: mov rbx, r11
    rbx = v7737;

    // 0x180ae2af0: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5477;

    // 0x180ae2af4: mov rax, qword ptr [rbp - 0x60]
    rax = v5821;

    // 0x180ae2b37: mov r11, r13
    r11 = v7441;

    // 0x180ae2b41: mov rcx, r11
    rcx = v7856;

    // 0x180ae2b48: mov rbx, r11
    rbx = v7856;

    // 0x180ae2b60: mov rcx, rbx
    rcx = v7896;

    // 0x180ae2b6a: sub rcx, qword ptr [rbp - 0x58]
    rcx = v7916;

    // 0x180ae2b6e: sub rcx, rsi
    rcx = v7924;

    // 0x180ae2b71: sub rcx, r8
    rcx = v7932;

    // 0x180ae2b88: add rdi, r8
    rdi = v7958;

    // 0x180ae2b96: add rdi, rax
    rdi = v7966;

    // 0x180ae2ba7: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2805;

    // 0x180ae2bae: imul rcx, r14
    rcx = t3;

    // 0x180ae2bb2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6032;

    // 0x180ae2bb6: imul rsi, r14
    rsi = v8008;

    // 0x180ae2bc4: imul rax, rsi
    rax = t4;

    // 0x180ae2bc8: add rax, rcx
    rax = t5;

    // 0x180ae2bd5: imul rdx, rsi
    rdx = t6;

    // 0x180ae2be7: imul r10, r14
    r10 = t7;

    // 0x180ae2beb: add r10, rdx
    r10 = t8;

    // 0x180ae2bee: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7554;

    // 0x180ae2bf2: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6651;

    // 0x180ae2bf6: or rsi, rdi
    rsi = v8058;

    // 0x180ae2bf9: or rsi, qword ptr [rbp - 0x20]
    rsi = v7016;

    // 0x180ae2bfd: or rsi, qword ptr [rbp - 0x28]
    rsi = v6900;

    // 0x180ae2c0b: mov rbx, r13
    rbx = v7441;

    // 0x180ae2c15: mov rcx, rbx
    rcx = v8092;

    // 0x180ae2c1c: mov r9, rbx
    r9 = v8092;

    // 0x180ae2c2a: imul r14, r8
    r14 = t9;

    // 0x180ae2c3f: mov r11, r13
    r11 = v7441;

    // 0x180ae2c49: mov rcx, r11
    rcx = v8151;

    // 0x180ae2c50: mov r10, r11
    r10 = v8151;

    // 0x180ae2c7f: mov rcx, r14
    rcx = v8125;

    // 0x180ae2c82: add rcx, rdx
    rcx = t10;

    // 0x180ae2c85: add rcx, r8
    rcx = t11;

    // 0x180ae2c88: add rax, rsi
    rax = v8026;

    // 0x180ae2c8b: sub rcx, rsi
    rcx = v8223;

    // 0x180ae2c98: add rdx, rcx
    rdx = t12;

    // 0x180ae2ca5: mov r10, qword ptr [rbp - 0x30]
    r10 = v4598;

    // 0x180ae2ca9: mov r9, r10
    r9 = v8259;

    // 0x180ae2cb3: mov rcx, r9
    rcx = v8270;

    // 0x180ae2cba: mov rsi, r9
    rsi = v8270;

    // 0x180ae2ccc: add rdx, rax
    rdx = v8231;

    // 0x180ae2ce0: mov r8, r10
    r8 = v8259;

    // 0x180ae2cea: mov rcx, r8
    rcx = v8344;

    // 0x180ae2cf1: mov r9, r8
    r9 = v8344;

    // 0x180ae2d3c: mov rax, qword ptr [rbp - 0x18]
    rax = v7987;

    // 0x180ae2d5c: mov r14, qword ptr [rbp - 0x128]
    r14 = v2818;

    // 0x180ae2d63: lea r9, [r14 + rbx]
    r9 = t13;

    // 0x180ae2d67: add r9, r10
    r9 = t14;

    // 0x180ae2d6a: or rdi, qword ptr [rbp - 0x10]
    rdi = v6032;

    // 0x180ae2d72: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6900;

    // 0x180ae2d76: mov rax, rsi
    rax = v8488;

    // 0x180ae2d79: or rax, rdi
    rax = v8470;

    // 0x180ae2d7f: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4856;

    // 0x180ae2d8d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2673;

    // 0x180ae2db0: imul rdx, r14
    rdx = t15;

    // 0x180ae2db7: mov rbx, rax
    rbx = v8492;

    // 0x180ae2dc8: or rbx, r13
    rbx = v8579;

    // 0x180ae2dcb: imul rbx, r9
    rbx = v8462;

    // 0x180ae2dcf: sub rdx, rbx
    rdx = t16;

    // 0x180ae2dd2: add r10, rdx
    r10 = t17;

    // 0x180ae2dd5: sub r9, rbx
    r9 = t18;

    // 0x180ae2dd8: add rbx, r11
    rbx = t19;

    // 0x180ae2ddb: mov r13, qword ptr [rbp - 0x20]
    r13 = v7016;

    // 0x180ae2de3: sub r9, r10
    r9 = v8613;

    // 0x180ae2de6: add rbx, r10
    rbx = v8621;

    // 0x180ae2df3: add r10, rbx
    r10 = t20;

    // 0x180ae2df6: mov rdx, r12
    rdx = v7976;

    // 0x180ae2df9: or rdx, qword ptr [rbp - 0x38]
    rdx = v7554;

    // 0x180ae2e01: add r10, r9
    r10 = v8653;

    // 0x180ae2e12: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4180;

    // 0x180ae2e35: mov r12, qword ptr [rbp - 0x30]
    r12 = v8384;

    // 0x180ae2e5a: mov r14, qword ptr [rbp - 0x50]
    r14 = v4878;

    // 0x180ae2e62: sub r11, r9
    r11 = v8703;

    // 0x180ae2e6f: mov r8, qword ptr [rbp - 0x140]
    r8 = v2940;

    // 0x180ae2e76: imul rbx, r8
    rbx = t21;

    // 0x180ae2e7a: lea r15, [r11 + r8]
    r15 = t22;

    // 0x180ae2e7e: add rbx, r11
    rbx = t23;

    // 0x180ae2e81: add r9, r10
    r9 = v8697;

    // 0x180ae2e84: mov r10, r15
    r10 = v8764;

    // 0x180ae2e87: imul r10, rax
    r10 = v8782;

    // 0x180ae2e8b: sub rbx, r10
    rbx = t24;

    // 0x180ae2e8e: sub r15, r10
    r15 = t25;

    // 0x180ae2e91: add r9, r10
    r9 = t26;

    // 0x180ae2e94: mov rdi, r13
    rdi = v8629;

    // 0x180ae2e9b: sub r15, rbx
    r15 = v8796;

    // 0x180ae2e9e: add r9, rbx
    r9 = v8804;

    // 0x180ae2ea5: add r9, r15
    r9 = v8826;

    // 0x180ae2eb9: mov r8, qword ptr [rbp - 0x148]
    r8 = v2953;

    // 0x180ae2ec4: mov r10, r14
    r10 = v8742;

    // 0x180ae2ed9: add r11, r9
    r11 = v8861;

    // 0x180ae2ef8: add rbx, r9
    rbx = v8887;

    // 0x180ae2efb: mov r13, rdx
    r13 = v8663;

    // 0x180ae2efe: mov r15, qword ptr [rbp - 0x58]
    r15 = v8470;

    // 0x180ae2f02: or r13, r15
    r13 = v8907;

    // 0x180ae2f05: or r13, rdi
    r13 = v8909;

    // 0x180ae2f08: or r13, rsi
    r13 = v8916;

    // 0x180ae2f0f: add rbx, r11
    rbx = v8877;

    // 0x180ae2f34: mov r8, qword ptr [rbp - 0x130]
    r8 = v3387;

    // 0x180ae2f5c: mov r8, qword ptr [rbp - 0x138]
    r8 = v3426;

    // 0x180ae2f63: sub r8, r11
    r8 = v9002;

    // 0x180ae2f66: imul r8, r13
    r8 = v9004;

    // 0x180ae2f6a: add r11, r9
    r11 = v8990;

    // 0x180ae2f6d: add r11, r8
    r11 = t27;

    // 0x180ae2f88: mov r8, qword ptr [rbp - 0x150]
    r8 = v2966;

    // 0x180ae2f8f: sub r8, r10
    r8 = t28;

    // 0x180ae2f9c: add r11, r8
    r11 = t29;

    // 0x180ae2f9f: mov rbx, r14
    rbx = v8742;

    // 0x180ae2fa2: or rbx, r13
    rbx = v8923;

    // 0x180ae2fa5: imul rbx, r11
    rbx = v9064;

    // 0x180ae2fb6: add r11, rbx
    r11 = t30;

    // 0x180ae2fb9: mov rax, rcx
    rax = v8515;

    // 0x180ae2fc3: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4767;

    // 0x180ae2fcd: or r8, qword ptr [rbp - 0x88]
    r8 = v9118;

    // 0x180ae2fde: imul rsi, r8
    rsi = v9132;

    // 0x180ae2fef: imul r10, qword ptr [rbp - 0x160]
    r10 = v2979;

    // 0x180ae3008: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3882;

    // 0x180ae3013: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2992;

    // 0x180ae3021: add r10, rdi
    r10 = v9171;

    // 0x180ae3035: mov r8, qword ptr [rbp - 0x170]
    r8 = v3005;

    // 0x180ae303c: imul r10, r8
    r10 = t31;

    // 0x180ae3040: mov r11, r14
    r11 = v8742;

    // 0x180ae3055: add rbx, r10
    rbx = v9208;

    // 0x180ae3062: imul r10, r8
    r10 = t32;

    // 0x180ae3074: add r12, r10
    r12 = v9234;

    // 0x180ae3077: imul r12, r13
    r12 = v9244;

    // 0x180ae307b: add r12, rbx
    r12 = t33;

    // 0x180ae308f: mov r11, qword ptr [rbp - 0x178]
    r11 = v3018;

    // 0x180ae3096: imul r10, r11
    r10 = t34;

    // 0x180ae309a: mov rbx, qword ptr [rbp - 0x158]
    rbx = v3407;

    // 0x180ae30a1: add r10, rbx
    r10 = t35;

    // 0x180ae30a4: mov rdi, r14
    rdi = v8742;

    // 0x180ae30ab: mov r8, qword ptr [rbp - 0x168]
    r8 = v3445;

    // 0x180ae30b2: sub r8, r10
    r8 = v9299;

    // 0x180ae30b5: imul r8, r15
    r8 = v9301;

    // 0x180ae30b9: add rbx, r11
    rbx = t36;

    // 0x180ae30bc: mov r11, rbx
    r11 = v9313;

    // 0x180ae30c9: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v4169;

    // 0x180ae30d4: mov r14, qword ptr [rbp - 0x48]
    r14 = v3031;

    // 0x180ae30d8: add r14, rcx
    r14 = v9327;

    // 0x180ae30de: mov r15, qword ptr [rbp - 0xa0]
    r15 = v8492;

    // 0x180ae30e5: or r15, rdi
    r15 = v9349;

    // 0x180ae30e8: imul r15, r14
    r15 = v9333;

    // 0x180ae30ef: mov r12, qword ptr [rbp - 0x20]
    r12 = v7016;

    // 0x180ae30fa: sub r14, rsi
    r14 = v9376;

    // 0x180ae3101: or rdx, r12
    rdx = v9370;

    // 0x180ae3104: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6900;

    // 0x180ae3108: or rdx, rdi
    rdx = v9403;

    // 0x180ae310b: mov rcx, r11
    rcx = v9321;

    // 0x180ae310e: sub rcx, r10
    rcx = v9412;

    // 0x180ae3111: sub rcx, r8
    rcx = t37;

    // 0x180ae3118: add r10, r9
    r10 = v8990;

    // 0x180ae311b: add r10, r8
    r10 = t38;

    // 0x180ae311e: add r10, rcx
    r10 = v9442;

    // 0x180ae3139: add rcx, rsi
    rcx = v9372;

    // 0x180ae313c: add r14, rcx
    r14 = v9483;

    // 0x180ae314d: mov r11, qword ptr [rbp - 0x180]
    r11 = v3057;

    // 0x180ae3154: mov rax, r11
    rax = v9512;

    // 0x180ae315a: mov rbx, rax
    rbx = v9516;

    // 0x180ae3167: mov rax, r11
    rax = v9512;

    // 0x180ae316e: add rdx, rax
    rdx = v9527;

    // 0x180ae3171: mov r14, qword ptr [rbp - 0x188]
    r14 = v3044;

    // 0x180ae317c: add rsi, rdx
    rsi = v9531;

    // 0x180ae3188: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6172;

    // 0x180ae31a0: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3487;

    // 0x180ae31b4: mov r9, rcx
    r9 = v9626;

    // 0x180ae31b7: mov rax, rcx
    rax = v9626;

    // 0x180ae31c1: mov r10, rax
    r10 = v9641;

    // 0x180ae31c4: mov rcx, rdx
    rcx = v9642;

    // 0x180ae31c7: add rcx, r9
    rcx = v9637;

    // 0x180ae31d4: mov r12, rcx
    r12 = v9650;

    // 0x180ae31de: mov r9, rax
    r9 = v9666;

    // 0x180ae31e1: mov rdi, rdx
    rdi = v9667;

    // 0x180ae31f2: add rdi, rax
    rdi = v9677;

    // 0x180ae31f5: add rdi, r12
    rdi = v9662;

    // 0x180ae31f8: add r9, rbx
    r9 = v9521;

    // 0x180ae320d: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7620;

    // 0x180ae322e: mov rax, r11
    rax = v9512;

    // 0x180ae3234: mov r8, rax
    r8 = v9750;

    // 0x180ae3237: add rdx, rbx
    rdx = v9742;

    // 0x180ae323e: add r14, rdx
    r14 = v9757;

    // 0x180ae324f: mov rax, r10
    rax = v9646;

    // 0x180ae3259: add rdx, r15
    rdx = v9790;

    // 0x180ae325c: add rdx, rcx
    rdx = v9779;

    // 0x180ae325f: add rax, r8
    rax = v9755;

    // 0x180ae3265: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x180ae326c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9491;

    // 0x180ae3280: add rax, r9
    rax = v9697;

    // 0x180ae32d3: mov r8, qword ptr [rbp - 0x50]
    r8 = v4878;

    // 0x180ae32db: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3070;

    // 0x180ae32e5: sub rdx, rcx
    rdx = v9937;

    // 0x180ae32e8: mov rsi, rdx
    rsi = v9945;

    // 0x180ae32f8: imul rdx, r13
    rdx = v9957;

    // 0x180ae32fc: add rcx, rax
    rcx = v9889;

    // 0x180ae3321: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2792;

    // 0x180ae3351: sub rcx, rax
    rcx = v10040;

    // 0x180ae3354: mov r14, qword ptr [rbp - 0x10]
    r14 = v6032;

    // 0x180ae3358: imul rcx, r14
    rcx = v10042;

    // 0x180ae3369: sub rdi, rax
    rdi = v10008;

    // 0x180ae3372: mov r15, qword ptr [rbp - 0x40]
    r15 = v6651;

    // 0x180ae337a: sub rdi, rdx
    rdi = v10074;

    // 0x180ae338a: mov r14, qword ptr [rbp - 0x28]
    r14 = v6900;

    // 0x180ae3392: mov r9, qword ptr [rbp - 0x110]
    r9 = v7085;

    // 0x180ae339c: sub r9, r8
    r9 = v10122;

    // 0x180ae339f: mov r10, r9
    r10 = v10130;

    // 0x180ae33af: mov r13, qword ptr [rbp - 0x20]
    r13 = v7016;

    // 0x180ae33bb: mov r11, rdi
    r11 = v10096;

    // 0x180ae33be: sub r11, r10
    r11 = v10158;

    // 0x180ae33d2: sub rdi, r8
    rdi = v10178;

    // 0x180ae33d5: sub rdi, r9
    rdi = v10186;

    // 0x180ae33d8: mov r11, qword ptr [rbp - 0x38]
    r11 = v7554;

    // 0x180ae33e0: sub rdi, rbx
    rdi = v10194;

    // 0x180ae33f0: add rcx, rax
    rcx = v10052;

    // 0x180ae33f3: add rcx, rdx
    rcx = v10226;

    // 0x180ae33f6: add rcx, r10
    rcx = v10234;

    // 0x180ae33f9: add rcx, rbx
    rcx = v10242;

    // 0x180ae3409: mov r10, qword ptr [rbp - 0x60]
    r10 = v7976;

    // 0x180ae3411: add rax, r8
    rax = v10260;

    // 0x180ae3426: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6032;

    // 0x180ae342a: imul rax, rdi
    rax = v10293;

    // 0x180ae344d: imul rax, rdi
    rax = v10322;

    // 0x180ae3470: imul rax, rdi
    rax = v10349;

    // 0x180ae3489: mov rax, qword ptr [rbp - 0x50]
    rax = v4878;

    // 0x180ae34a9: add rax, rcx
    rax = v10388;

    // 0x180ae34ac: imul rax, rdi
    rax = v10390;

    // 0x180ae34c4: sub rcx, rsi
    rcx = v10402;

    // 0x180ae34d9: sub rcx, rdi
    rcx = v10424;

    // 0x180ae34ed: sub rcx, r8
    rcx = v10440;

    // 0x180ae3501: sub rcx, r9
    rcx = v10462;

    // 0x180ae350b: mov r10, qword ptr [rbp - 0x198]
    r10 = v2831;

    // 0x180ae3512: mov r11, qword ptr [rbp - 0x18]
    r11 = v8437;

    // 0x180ae3520: add rax, rdx
    rax = v10398;

    // 0x180ae3523: add rax, rsi
    rax = v10524;

    // 0x180ae3526: add rax, rdi
    rax = v10532;

    // 0x180ae3529: add rax, r8
    rax = v10540;

    // 0x180ae352c: add rax, r9
    rax = v10548;

    // 0x180ae352f: add rax, rcx
    rax = v10556;

    // 0x180ae3549: pop rbp
    rbp = v2057;

    // 0x180eb1cb5: mov rbp, rsp
    rbp = v10603;

    // 0x180eb1cbf: mov r9, qword ptr [r12 + 0x120]
    r9 = v9256;

    // 0x180eb1cc7: mov rsi, qword ptr [r12 + 0x138]
    rsi = v9450;

    // 0x180eb1cd6: mov rdx, qword ptr [r12 + 0x1b0]
    rdx = v10355;

    // 0x180eb1ce8: mov rax, rsi
    rax = v10627;

    // 0x180eb1ceb: and rax, rdi
    rax = t39;

    // 0x180eb1cee: lea rcx, [rsi + 8]
    rcx = t40;

    // 0x180eb1cf2: and rcx, rdi
    rcx = t41;

    // 0x180eb1cf5: shr rsi, 0x28
    rsi = t42;

    // 0x180eb1cfc: adc esi, 0
    rsi = t43;

    // 0x180eb1cff: shl rsi, 0x28
    rsi = t44;

    // 0x180eb1d03: or rsi, rcx
    rsi = t45;

    // 0x180eb1d34: mov r14, rdi
    r14 = v10744;

    // 0x180eb1d37: sub r14, rsi
    r14 = t46;

    // 0x180eb1d7b: mov rdx, r9
    rdx = v10625;

    // 0x180eb1d7e: mov r11, r9
    r11 = v10625;

    // 0x180eb1d81: xor r11, r8
    r11 = t47;

    // 0x180eb1d84: imul r11, r8
    r11 = t48;

    // 0x180eb1d88: mov rcx, r11
    rcx = v10835;

    // 0x180eb1d8b: shr rcx, 0x3c
    rcx = t49;

    // 0x180eb1d8f: mov r9, r11
    r9 = v10835;

    // 0x180eb1d92: shr r9, 0x20
    r9 = t50;

    // 0x180eb1d96: shr r9, cl
    r9 = t51;

    // 0x180eb1da3: mov r15, rdx
    r15 = v10824;

    // 0x180eb1da6: xor r15, r13
    r15 = t52;

    // 0x180eb1da9: imul r15, r13
    r15 = t53;

    // 0x180eb1dad: mov rcx, r15
    rcx = v10875;

    // 0x180eb1db0: shr rcx, 0x3c
    rcx = t54;

    // 0x180eb1db4: mov rax, r15
    rax = v10875;

    // 0x180eb1db7: shr rax, 0x20
    rax = t55;

    // 0x180eb1dbb: shr rax, cl
    rax = t56;

    // 0x180eb1dbe: xor r9, r11
    r9 = t57;

    // 0x180eb1dc1: imul r9, r8
    r9 = t58;

    // 0x180eb1dc5: xor rax, r15
    rax = t59;

    // 0x180eb1dc8: imul rax, r13
    rax = t60;

    // 0x180eb1dcc: xor r9, rax
    r9 = t61;

    // 0x180eb1dcf: mov r13, rax
    r13 = v10922;

    // 0x180eb1ddc: xor r8, r9
    r8 = t62;

    // 0x180eb1de9: mov r11, rdx
    r11 = v10824;

    // 0x180eb1dec: mov rax, rdx
    rax = v10824;

    // 0x180eb1df6: xor r11, r9
    r11 = t63;

    // 0x180eb1df9: imul r11, r9
    r11 = t64;

    // 0x180eb1dfd: mov rcx, r11
    rcx = v10968;

    // 0x180eb1e00: shr rcx, 0x3c
    rcx = t65;

    // 0x180eb1e04: mov r15, r11
    r15 = v10968;

    // 0x180eb1e07: shr r15, 0x20
    r15 = t66;

    // 0x180eb1e0b: shr r15, cl
    r15 = t67;

    // 0x180eb1e0e: xor r15, r11
    r15 = t68;

    // 0x180eb1e11: imul r15, r9
    r15 = t69;

    // 0x180eb1e15: mov rdx, r13
    rdx = v10933;

    // 0x180eb1e1c: xor r15, r13
    r15 = t70;

    // 0x180eb1e29: xor r9, r15
    r9 = t71;

    // 0x180eb1e36: mov r15, rax
    r15 = v10948;

    // 0x180eb1e39: xor r15, r11
    r15 = t72;

    // 0x180eb1e3c: imul r15, r11
    r15 = t73;

    // 0x180eb1e40: mov rcx, r15
    rcx = v11048;

    // 0x180eb1e43: shr rcx, 0x3c
    rcx = t74;

    // 0x180eb1e47: mov r13, r15
    r13 = v11048;

    // 0x180eb1e4a: shr r13, 0x20
    r13 = t75;

    // 0x180eb1e4e: shr r13, cl
    r13 = t76;

    // 0x180eb1e51: or r9, r8
    r9 = t77;

    // 0x180eb1e54: xor r13, r15
    r13 = t78;

    // 0x180eb1e57: imul r13, r11
    r13 = t79;

    // 0x180eb1e5b: xor r13, rdx
    r13 = t80;

    // 0x180eb1e68: xor rcx, r13
    rcx = t81;

    // 0x180eb1e6b: or rcx, r9
    rcx = t82;

    // 0x180eb1e73: sete al
    rax = t83;

    // 0x180eb1e79: mov rcx, rax
    rcx = v11122;

    // 0x180eb1e89: or rax, rcx
    rax = v11151;

    // 0x180eb1e96: imul rcx, rax
    rcx = v11165;

    // 0x180eb1ea4: imul r8, rax
    r8 = v11171;

    // 0x180eb1ed0: mov rax, qword ptr [r12 + 0x188]
    rax = v9857;

    // 0x180eb1eea: mov rax, qword ptr [r12]
    rax = v8429;

    // 0x180eb1ef5: mov rax, qword ptr [r12 + 8]
    rax = v8314;

    // 0x180eb1f01: mov rax, qword ptr [r12 + 0x38]
    rax = v8674;

    // 0x180eb1f0d: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180eb1f19: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180eb1f25: mov rax, qword ptr [r12 + 0x80]
    rax = v8838;

    // 0x180eb1f34: mov rax, qword ptr [r12 + 0x88]
    rax = v8934;

    // 0x180eb1f40: mov rax, qword ptr [r12 + 0xa0]
    rax = v9024;

    // 0x180eb1f4c: mov rax, qword ptr [r12 + 0xb8]
    rax = v9095;

    // 0x180eb1f58: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180eb1f60: mov rax, qword ptr [r12 + 0xc8]
    rax = v9148;

    // 0x180eb1f6c: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x180eb1f74: mov rax, qword ptr [r12 + 0xf8]
    rax = v9185;

    // 0x180eb1f83: mov rax, qword ptr [r12 + 0x170]
    rax = v9828;

    // 0x180eb1f92: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180eb1f9e: mov rax, qword ptr [r12 + 0x180]
    rax = v9849;

    // 0x180eb1fad: mov rax, qword ptr [r12 + 0x190]
    rax = v9987;

    // 0x180eb1fbc: mov rax, qword ptr [r12 + 0x198]
    rax = v10274;

    // 0x180eb1fcb: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10303;

    // 0x180eb200d: or rax, rcx
    rax = v11498;

    // 0x180eb2010: mov rcx, rdi
    rcx = v10744;

    // 0x180eb2016: mov r12, qword ptr [rbp - 0x30]
    r12 = v10731;

    // 0x180eb201e: mov r13, qword ptr [rbp - 0x20]
    r13 = v10640;

    // 0x180eb204b: or rax, rcx
    rax = v11585;

    // 0x180eb204e: mov rcx, rdi
    rcx = v10744;

    // 0x180eb205c: mov rcx, rax
    rcx = v11636;

    // 0x180eb2077: or rax, r9
    rax = v11649;

    // 0x180eb207a: mov rcx, rdi
    rcx = v10744;

    // 0x180eb209e: mov rax, r9
    rax = v11728;

    // 0x180eb20ba: or r9, rcx
    r9 = v11752;

    // 0x180eb20ca: mov rsi, rdi
    rsi = v10744;

    // 0x180eb20d0: mov rax, rdi
    rax = v11807;

    // 0x180eb2115: mov r14, r10
    r14 = v11878;

    // 0x180eb211f: imul rax, rcx
    rax = v11827;

    // 0x180eb2126: mov r10, r11
    r10 = v11364;

    // 0x180eb2161: sub rdi, rcx
    rdi = v11977;

    // 0x180eb2174: add r11, rcx
    r11 = v12003;

    // 0x180eb217b: add r11, rax
    r11 = v12011;

    // 0x180eb2188: mov r10, r8
    r10 = v11379;

    // 0x180eb218b: xor r10, rax
    r10 = t84;

    // 0x180eb218e: imul r10, rax
    r10 = t85;

    // 0x180eb2192: mov rcx, r10
    rcx = v12042;

    // 0x180eb2195: shr rcx, 0x3c
    rcx = t86;

    // 0x180eb2199: mov rdi, r10
    rdi = v12042;

    // 0x180eb219c: shr rdi, 0x20
    rdi = t87;

    // 0x180eb21a0: shr rdi, cl
    rdi = t88;

    // 0x180eb21a3: xor rdi, r10
    rdi = t89;

    // 0x180eb21b0: mov r14, r8
    r14 = v11379;

    // 0x180eb21b3: xor r14, r10
    r14 = t90;

    // 0x180eb21b6: imul r14, r10
    r14 = t91;

    // 0x180eb21ba: mov rcx, r14
    rcx = v12089;

    // 0x180eb21bd: shr rcx, 0x3c
    rcx = t92;

    // 0x180eb21c1: mov rbx, r14
    rbx = v12089;

    // 0x180eb21c4: shr rbx, 0x20
    rbx = t93;

    // 0x180eb21c8: shr rbx, cl
    rbx = t94;

    // 0x180eb21cb: imul rdi, rax
    rdi = t95;

    // 0x180eb21cf: xor rbx, r14
    rbx = t96;

    // 0x180eb21d2: imul rbx, r10
    rbx = t97;

    // 0x180eb21e0: mov r10, r8
    r10 = v11379;

    // 0x180eb21e3: xor r10, rax
    r10 = t98;

    // 0x180eb21e6: imul r10, rax
    r10 = t99;

    // 0x180eb21ea: mov rcx, r10
    rcx = v12144;

    // 0x180eb21ed: shr rcx, 0x3c
    rcx = t100;

    // 0x180eb21f1: mov r14, r10
    r14 = v12144;

    // 0x180eb21f4: shr r14, 0x20
    r14 = t101;

    // 0x180eb21f8: shr r14, cl
    r14 = t102;

    // 0x180eb21fb: xor r14, r10
    r14 = t103;

    // 0x180eb21fe: imul r14, rax
    r14 = t104;

    // 0x180eb2202: xor r14, rdi
    r14 = t105;

    // 0x180eb220f: xor rax, r14
    rax = t106;

    // 0x180eb221c: mov r14, r8
    r14 = v11379;

    // 0x180eb221f: xor r14, r10
    r14 = t107;

    // 0x180eb2222: imul r14, r10
    r14 = t108;

    // 0x180eb2226: mov rcx, r14
    rcx = v12211;

    // 0x180eb2229: shr rcx, 0x3c
    rcx = t109;

    // 0x180eb222d: mov r15, r14
    r15 = v12211;

    // 0x180eb2230: shr r15, 0x20
    r15 = t110;

    // 0x180eb2234: shr r15, cl
    r15 = t111;

    // 0x180eb2237: xor r15, r14
    r15 = t112;

    // 0x180eb223a: imul r15, r10
    r15 = t113;

    // 0x180eb223e: xor r15, rdi
    r15 = t114;

    // 0x180eb224b: xor rcx, r15
    rcx = t115;

    // 0x180eb224e: xor rbx, rdi
    rbx = t116;

    // 0x180eb2262: add r10, rbx
    r10 = t117;

    // 0x180eb2268: or rcx, rax
    rcx = t118;

    // 0x180eb2273: sete r14b
    r14 = t119;

    // 0x180eb2281: xor r8, rax
    r8 = t120;

    // 0x180eb2284: imul r8, rax
    r8 = t121;

    // 0x180eb2288: mov rcx, r8
    rcx = v12333;

    // 0x180eb228b: shr rcx, 0x3c
    rcx = t122;

    // 0x180eb228f: mov rsi, r8
    rsi = v12333;

    // 0x180eb2292: shr rsi, 0x20
    rsi = t123;

    // 0x180eb2296: shr rsi, cl
    rsi = t124;

    // 0x180eb22a3: mov r9, qword ptr [rbp - 0x50]
    r9 = v11407;

    // 0x180eb22ab: xor rsi, r8
    rsi = t125;

    // 0x180eb22ae: imul rsi, rax
    rsi = t126;

    // 0x180eb22b2: xor rsi, rdi
    rsi = t127;

    // 0x180eb22c7: sete al
    rax = t128;

    // 0x180eb22ca: and eax, r14d
    rax = t129;

    // 0x180eb22cd: mov r9, rax
    r9 = v12410;

    // 0x180eb22f0: mov rsi, rax
    rsi = v12432;

    // 0x180eb22f3: mov rbx, rax
    rbx = v12432;

    // 0x180eb22f6: xor rsi, rdx
    rsi = v12436;

    // 0x180eb22fd: mov rcx, rsi
    rcx = v12449;

    // 0x180eb2304: mov rax, rsi
    rax = v12449;

    // 0x180eb231b: mov r8, rbx
    r8 = v12440;

    // 0x180eb231e: xor r8, rdi
    r8 = v12485;

    // 0x180eb2325: mov rcx, r8
    rcx = v12496;

    // 0x180eb232c: mov rsi, r8
    rsi = v12496;

    // 0x180eb234e: mov rdi, rbx
    rdi = v12440;

    // 0x180eb2351: xor rdi, rdx
    rdi = v12547;

    // 0x180eb2358: mov rcx, rdi
    rcx = v12558;

    // 0x180eb235f: mov r8, rdi
    r8 = v12558;

    // 0x180eb238d: imul r10, r9
    r10 = t130;

    // 0x180eb23a1: sub rsi, r10
    rsi = t131;

    // 0x180eb23b8: mov r8, rbx
    r8 = v12440;

    // 0x180eb23c2: xor r8, rdi
    r8 = v12659;

    // 0x180eb23c9: mov rcx, r8
    rcx = v12681;

    // 0x180eb23d0: mov r9, r8
    r9 = v12681;

    // 0x180eb23e1: mov rdi, r12
    rdi = v11545;

    // 0x180eb23fc: mov r14, rdx
    r14 = v12754;

    // 0x180eb240d: mov r9, rbx
    r9 = v12440;

    // 0x180eb2410: xor r9, rdi
    r9 = v12760;

    // 0x180eb2417: mov rcx, r9
    rcx = v12771;

    // 0x180eb241e: mov r8, r9
    r8 = v12771;

    // 0x180eb2440: add rsi, r10
    rsi = v12623;

    // 0x180eb2443: mov rcx, r8
    rcx = v12829;

    // 0x180eb2446: sub rcx, rsi
    rcx = t132;

    // 0x180eb2453: add rax, rcx
    rax = t133;

    // 0x180eb245a: add rax, rsi
    rax = v12847;

    // 0x180eb2467: mov r9, qword ptr [rbp - 0x90]
    r9 = v11446;

    // 0x180eb246e: mov rdi, r9
    rdi = v12889;

    // 0x180eb2478: mov rcx, rdi
    rcx = v12900;

    // 0x180eb247f: mov rdx, rdi
    rdx = v12900;

    // 0x180eb2496: mov r10, r9
    r10 = v12889;

    // 0x180eb2499: mov rbx, r9
    rbx = v12889;

    // 0x180eb24a3: mov rcx, r10
    rcx = v12949;

    // 0x180eb24aa: mov r9, r10
    r9 = v12949;

    // 0x180eb24cc: mov rdi, rbx
    rdi = v12940;

    // 0x180eb24cf: mov r14, rbx
    r14 = v12940;

    // 0x180eb24d9: mov rcx, rdi
    rcx = v13013;

    // 0x180eb24e0: mov r10, rdi
    r10 = v13013;

    // 0x180eb24e7: shr r10, cl
    r10 = v13028;

    // 0x180eb250e: mov r8, r13
    r8 = v11551;

    // 0x180eb2514: mov r13, qword ptr [rbp - 0x18]
    r13 = v11878;

    // 0x180eb2525: sub rdi, rax
    rdi = t134;

    // 0x180eb254a: mov r10, r14
    r10 = v13004;

    // 0x180eb254d: mov rdx, r14
    rdx = v13004;

    // 0x180eb2557: mov rcx, r10
    rcx = v13151;

    // 0x180eb255e: mov r14, r10
    r14 = v13151;

    // 0x180eb25a5: mov r14, rsi
    r14 = v13235;

    // 0x180eb25b2: mov r11, rdx
    r11 = v13142;

    // 0x180eb25bc: mov rcx, r11
    rcx = v13255;

    // 0x180eb25c3: mov rdx, r11
    rdx = v13255;

    // 0x180eb25de: mov rcx, rdx
    rcx = v13295;

    // 0x180eb25e1: sub rcx, rax
    rcx = t135;

    // 0x180eb25e4: sub rcx, rdi
    rcx = v13315;

    // 0x180eb25f1: add r9, rcx
    r9 = t136;

    // 0x180eb25fe: mov r11, qword ptr [rbp - 0xa8]
    r11 = v10824;

    // 0x180eb2605: xor r11, r10
    r11 = t137;

    // 0x180eb2608: imul r11, r10
    r11 = t138;

    // 0x180eb260c: mov rcx, r11
    rcx = v13352;

    // 0x180eb260f: shr rcx, 0x3c
    rcx = t139;

    // 0x180eb2613: mov rdx, r11
    rdx = v13352;

    // 0x180eb2616: shr rdx, 0x20
    rdx = t140;

    // 0x180eb261a: shr rdx, cl
    rdx = t141;

    // 0x180eb261d: xor rdx, r11
    rdx = t142;

    // 0x180eb2620: imul rdx, r10
    rdx = t143;

    // 0x180eb2624: xor rdx, qword ptr [rbp - 0x38]
    rdx = t144;

    // 0x180eb2637: add rcx, rax
    rcx = v12879;

    // 0x180eb263a: mov r10, rdx
    r10 = v13392;

    // 0x180eb263d: sub r10, rax
    r10 = t145;

    // 0x180eb2640: sub r10, rdi
    r10 = v13426;

    // 0x180eb2643: sub r10, r9
    r10 = v13434;

    // 0x180eb2646: mov rsi, r8
    rsi = v13078;

    // 0x180eb2660: sub rax, rcx
    rax = t146;

    // 0x180eb2667: sub r10, rax
    r10 = v13442;

    // 0x180eb2674: add rdi, r10
    rdi = t147;

    // 0x180eb2677: add rcx, qword ptr [rbp - 0xb0]
    rcx = t148;

    // 0x180eb267e: add rcx, rax
    rcx = v13506;

    // 0x180eb268b: add rax, rcx
    rax = t149;

    // 0x180eb2693: add rax, rdi
    rax = v13524;

    // 0x180eb26ab: sub rcx, r12
    rcx = v13564;

    // 0x180eb26c9: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v11260;

    // 0x180eb26d0: imul rdi, rdx
    rdi = t150;

    // 0x180eb26d4: mov r13, qword ptr [rbp - 0x30]
    r13 = v12800;

    // 0x180eb26d8: mov rbx, r13
    rbx = v13600;

    // 0x180eb26e2: or rbx, r15
    rbx = v12629;

    // 0x180eb26e9: add rax, r12
    rax = v13182;

    // 0x180eb26ec: mov r10, qword ptr [rbp - 0xb8]
    r10 = v10627;

    // 0x180eb26f3: sub r10, qword ptr [rbp - 0x58]
    r10 = t151;

    // 0x180eb26fb: sub r12, qword ptr [rbp - 0x40]
    r12 = v13182;

    // 0x180eb2711: mov r11, rbx
    r11 = v13660;

    // 0x180eb2718: add r11, rdi
    r11 = v13596;

    // 0x180eb2729: mov rsi, qword ptr [rbp - 0x98]
    rsi = v11286;

    // 0x180eb2738: imul r15, rdx
    r15 = t152;

    // 0x180eb273c: add rdi, r15
    rdi = t153;

    // 0x180eb2749: add rcx, rdi
    rcx = t154;

    // 0x180eb275a: add rdi, r15
    rdi = t155;

    // 0x180eb2767: add r15, rdi
    r15 = t156;

    // 0x180eb2774: mov rsi, rdx
    rsi = v13594;

    // 0x180eb2777: imul rdi, rdx
    rdi = t157;

    // 0x180eb277b: imul rsi, r9
    rsi = t158;

    // 0x180eb277f: add rcx, rbx
    rcx = v13708;

    // 0x180eb2782: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13101;

    // 0x180eb278a: sub rbx, rcx
    rbx = v13680;

    // 0x180eb278d: add r15, rbx
    r15 = v13732;

    // 0x180eb2790: add rdi, rbx
    rdi = v13744;

    // 0x180eb2793: add rsi, rbx
    rsi = v13748;

    // 0x180eb2796: mov r9, rsi
    r9 = v13790;

    // 0x180eb2799: add rcx, r11
    rcx = v13672;

    // 0x180eb279c: mov r8, r14
    r8 = v13242;

    // 0x180eb27a7: sub rdi, r15
    rdi = v13782;

    // 0x180eb27aa: sub r9, r15
    r9 = v13798;

    // 0x180eb27ad: add rcx, r15
    rcx = v13800;

    // 0x180eb27b0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v13461;

    // 0x180eb27b8: sub r9, rdi
    r9 = v13833;

    // 0x180eb27bb: add rcx, rdi
    rcx = v13841;

    // 0x180eb27be: mov r14, qword ptr [rbp - 0x68]
    r14 = v11122;

    // 0x180eb27c6: add rcx, r9
    rcx = v13863;

    // 0x180eb27d8: sub rdi, rax
    rdi = v13887;

    // 0x180eb27f6: mov rbx, qword ptr [rbp - 0x118]
    rbx = v11273;

    // 0x180eb27fd: imul rdi, rbx
    rdi = t159;

    // 0x180eb2801: sub rbx, rax
    rbx = v13915;

    // 0x180eb2804: sub rdi, rax
    rdi = v13917;

    // 0x180eb280b: sub rbx, r9
    rbx = v13921;

    // 0x180eb280e: sub rdi, r9
    rdi = v13929;

    // 0x180eb2811: mov r13, qword ptr [rbp - 0x120]
    r13 = v11312;

    // 0x180eb2818: mov rax, r13
    rax = v13955;

    // 0x180eb281b: mov r11, qword ptr [rbp - 0x110]
    r11 = v11459;

    // 0x180eb2822: sub rax, r11
    rax = t160;

    // 0x180eb2825: mov r9, qword ptr [rbp - 0x88]
    r9 = v11472;

    // 0x180eb283f: add rax, r11
    rax = v13959;

    // 0x180eb2850: mov rax, qword ptr [rbp - 0x128]
    rax = v11381;

    // 0x180eb285e: add r9, rax
    r9 = v14014;

    // 0x180eb286b: imul rax, r13
    rax = t161;

    // 0x180eb286f: or r8, rsi
    r8 = v13849;

    // 0x180eb2872: sub r13, r9
    r13 = t162;

    // 0x180eb2879: or r8, rdx
    r8 = v13760;

    // 0x180eb2880: add r15, rbx
    r15 = v14068;

    // 0x180eb2883: sub rdi, rbx
    rdi = v13947;

    // 0x180eb288a: mov rbx, r14
    rbx = v13871;

    // 0x180eb288d: add rdi, r15
    rdi = v14072;

    // 0x180eb2890: mov r14, qword ptr [rbp - 0x130]
    r14 = v11299;

    // 0x180eb2897: mov r15, qword ptr [rbp - 0x58]
    r15 = v11351;

    // 0x180eb289b: sub r14, r15
    r14 = t163;

    // 0x180eb289e: add r15, r10
    r15 = v14104;

    // 0x180eb28a1: sub r14, r10
    r14 = v14106;

    // 0x180eb28a4: mov r10, rbx
    r10 = v14092;

    // 0x180eb28a7: or r10, r8
    r10 = v14061;

    // 0x180eb28ae: add r14, r15
    r14 = v14114;

    // 0x180eb28b1: sub rax, r9
    rax = t164;

    // 0x180eb28b4: add r9, r13
    r9 = v14028;

    // 0x180eb28b7: sub rax, r13
    rax = v14151;

    // 0x180eb28be: add rax, r9
    rax = v14159;

    // 0x180eb28cb: mov r10, qword ptr [rbp - 0x70]
    r10 = v11325;

    // 0x180eb28d7: add r9, r10
    r9 = v14189;

    // 0x180eb28e4: mov r15, qword ptr [rbp - 0x78]
    r15 = v11338;

    // 0x180eb28e8: imul r10, r15
    r10 = t165;

    // 0x180eb28f0: mov rdx, rbx
    rdx = v14092;

    // 0x180eb28f3: add r10, r15
    r10 = v14209;

    // 0x180eb28f6: add r12, qword ptr [rbp - 0x40]
    r12 = v12309;

    // 0x180eb2904: mov r15, qword ptr [rbp - 0x80]
    r15 = v11366;

    // 0x180eb2908: imul rbx, r15
    rbx = t166;

    // 0x180eb290c: sub r15, r12
    r15 = v14239;

    // 0x180eb2913: sub rbx, r12
    rbx = v14241;

    // 0x180eb2916: add r12, r15
    r12 = v14253;

    // 0x180eb2919: sub rbx, r15
    rbx = v14257;

    // 0x180eb2920: mov r15, rdx
    r15 = v14219;

    // 0x180eb2923: add rbx, r12
    rbx = v14265;

    // 0x180eb2953: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v13211;

    // 0x180eb2961: mov r8, qword ptr [rbp - 0x38]
    r8 = v13536;

    // 0x180eb2965: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v9826;

    // 0x180eb2997: mov r8, rsi
    r8 = v14358;

    // 0x180eb299e: mov rax, qword ptr [rbp - 0x108]
    rax = v12267;

    // 0x180eb29a5: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v12829;

    // 0x180eb29ac: sub rcx, rax
    rcx = t167;

    // 0x180eb29b9: add rbx, rcx
    rbx = t168;

    // 0x180eb29bc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12800;

    // 0x180eb29c4: add rbx, rax
    rbx = v14452;

    // 0x180eb29d1: sub r13, rbx
    r13 = t169;

    // 0x180eb29d4: mov r10, qword ptr [rbp - 0x10]
    r10 = v13101;

    // 0x180eb29dc: mov rax, qword ptr [rbp - 0xe0]
    rax = v13295;

    // 0x180eb29e3: sub rax, rbx
    rax = t170;

    // 0x180eb29e6: sub rax, r13
    rax = v14506;

    // 0x180eb29f3: add r9, rax
    r9 = t171;

    // 0x180eb29f6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v13242;

    // 0x180eb2a0a: add rax, rbx
    rax = v14480;

    // 0x180eb2a17: sub r9, rax
    r9 = t172;

    // 0x180eb2a24: mov rdx, r15
    rdx = v14285;

    // 0x180eb2a27: mov rax, qword ptr [rbp - 0x28]
    rax = v13461;

    // 0x180eb2a2b: or rdx, rax
    rdx = v14600;

    // 0x180eb2a44: imul rdi, qword ptr [rbp - 0x50]
    rdi = t173;

    // 0x180eb2a53: add r15, rdi
    r15 = t174;

    // 0x180eb2a56: mov r9, qword ptr [rbp - 0xd0]
    r9 = v12629;

    // 0x180eb2a61: sub rdi, r15
    rdi = v14637;

    // 0x180eb2a6e: mov r12, r8
    r12 = v14448;

    // 0x180eb2a71: add rdx, rdi
    rdx = t175;

    // 0x180eb2a7c: mov r8, rcx
    r8 = v14474;

    // 0x180eb2a7f: sub rdi, rdx
    rdi = v14657;

    // 0x180eb2a8c: add r14, rdi
    r14 = t176;

    // 0x180eb2a93: sub rdi, r14
    rdi = v14694;

    // 0x180eb2aa0: add r11, rdi
    r11 = t177;

    // 0x180eb2aa7: sub rdi, r11
    rdi = v14716;

    // 0x180eb2ab4: add r10, rdi
    r10 = t178;

    // 0x180eb2ac3: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10824;

    // 0x180eb2aca: mov rsi, qword ptr [rbp - 0x48]
    rsi = v14317;

    // 0x180eb2ace: lea rax, [rsi + rcx]
    rax = t179;

    // 0x180eb2ad2: imul rdx, rax
    rdx = v14775;

    // 0x180eb2ae0: imul rax, rcx
    rax = t180;

    // 0x180eb2ae4: add rax, rsi
    rax = t181;

    // 0x180eb2ae7: sub rax, rdx
    rax = t182;

    // 0x180eb2aea: add rdx, qword ptr [rbp - 0x58]
    rdx = t183;

    // 0x180eb2af8: add rcx, rdx
    rcx = t184;

    // 0x180eb2afb: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11122;

    // 0x180eb2b03: add rcx, rax
    rcx = v14813;

    // 0x180eb2b18: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10627;

    // 0x180eb2b1f: imul rax, rcx
    rax = t185;

    // 0x180eb2b27: add rax, rcx
    rax = v14848;

    // 0x180eb2b32: mov rax, qword ptr [rbp - 0x138]
    rax = v11728;

    // 0x180eb2b39: mov rcx, qword ptr [rbp - 0x100]
    rcx = v12440;

    // 0x180eb2b40: sub rcx, rax
    rcx = v14879;

    // 0x180eb2b47: add rcx, rax
    rcx = v14877;

    // 0x180eb2b54: mov rax, qword ptr [rbp - 0xa0]
    rax = v11394;

    // 0x180eb2b5f: sub rsi, rcx
    rsi = v14905;

    // 0x180eb2b62: mov r9, rcx
    r9 = v14893;

    // 0x180eb2b69: mov rcx, rax
    rcx = v14903;

    // 0x180eb2b6c: mov r8, rax
    r8 = v14903;

    // 0x180eb2b6f: mov rax, qword ptr [rbp - 0x90]
    rax = v11446;

    // 0x180eb2b81: add rcx, rax
    rcx = v14927;

    // 0x180eb2b92: sub rdx, r9
    rdx = v14951;

    // 0x180eb2b95: sub rdx, rsi
    rdx = v14955;

    // 0x180eb2bab: sub rax, r9
    rax = v14977;

    // 0x180eb2bae: sub rax, rsi
    rax = v14981;

    // 0x180eb2bb1: sub rax, rdx
    rax = v14989;

    // 0x180eb2bb9: sub r8, r9
    r8 = v14925;

    // 0x180eb2bc0: sub r8, rsi
    r8 = v15009;

    // 0x180eb2bc3: add rcx, rdx
    rcx = v14971;

    // 0x180eb2bc6: sub r8, rdx
    r8 = v15019;

    // 0x180eb2bc9: add rcx, rax
    rcx = v15005;

    // 0x180eb2bcc: sub r8, rax
    r8 = v15035;

    // 0x180eb2bd4: add r8, rcx
    r8 = v15043;

    // 0x180eb2bdf: mov rcx, qword ptr [rbp - 0x158]
    rcx = v11200;

    // 0x180eb2be6: mov rdx, qword ptr [rbp - 0x140]
    rdx = v11420;

    // 0x180eb2bf1: mov rax, qword ptr [rbp - 0x150]
    rax = v11179;

    // 0x180eb2bfb: add rdx, rcx
    rdx = v15086;

    // 0x180eb2bfe: add rdx, qword ptr [rbp - 0x160]
    rdx = v11221;

    // 0x180eb2c1f: mov rcx, qword ptr [rbp - 0x148]
    rcx = v11433;

    // 0x180eb2c2a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11122;

    // 0x180eb2c32: add rax, rcx
    rax = v15137;

    // 0x180eb2c3d: mov rax, qword ptr [rbp - 0xf0]
    rax = v13392;

    // 0x180eb2c44: sub rax, rbx
    rax = t186;

    // 0x180eb2c47: sub rax, r13
    rax = v15170;

    // 0x180eb2c4a: sub rax, qword ptr [rbp - 0x40]
    rax = v15178;

    // 0x180eb2c4e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v14620;

    // 0x180eb2c52: sub rax, rdx
    rax = v15186;

    // 0x180eb2c55: mov rcx, rax
    rcx = v15196;

    // 0x180eb2c62: add rax, rcx
    rax = t187;

    // 0x180eb2c65: add rbx, qword ptr [rbp - 0xb0]
    rbx = t188;

    // 0x180eb2c6c: add rbx, qword ptr [rbp - 0x60]
    rbx = v15216;

    // 0x180eb2c70: add rbx, rdx
    rbx = v15224;

    // 0x180eb2c7d: add rcx, rbx
    rcx = t189;

    // 0x180eb2c84: add rcx, rax
    rcx = v15242;

    // 0x180eb2c8f: mov rax, qword ptr [rbp - 0x50]
    rax = v12410;

    // 0x180eb2c9d: imul rax, rcx
    rax = t190;

    // 0x180eb2ca1: sub rdi, r10
    rdi = v14738;

    // 0x180eb2ca4: add rdi, rcx
    rdi = t191;

    // 0x180eb2cab: add rax, qword ptr [rbp - 0x98]
    rax = t192;

    // 0x180eb2cb2: add rax, r15
    rax = v15301;

    // 0x180eb2cb5: add rax, qword ptr [rbp - 0x80]
    rax = v15309;

    // 0x180eb2cb9: add rax, r14
    rax = v15317;

    // 0x180eb2cbc: add rax, r11
    rax = v15325;

    // 0x180eb2cbf: add rax, r10
    rax = v15333;

    // 0x180eb2cc2: add rax, rdi
    rax = v15341;

    // 0x180eb2ccf: add rcx, rax
    rcx = t193;

    // 0x180eb2cd2: add rcx, qword ptr [rbp - 0x38]
    rcx = t194;

    // 0x180eb2cdd: pop rbp
    rbp = v10598;

    // 0x1803ef271: mov rsp, r12
    rsp = v14667;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13877;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14094;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14143;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14179;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v14199;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14221;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9095;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14287;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9185;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14827;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v14858;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15063;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v15149;

    // 0x18006a488: mov rdx, qword ptr [r9 + 8]
    rdx = v15429;

    // 0x18006a490: mov rcx, qword ptr [rcx]
    rcx = v15481;

    // 0x180390143: pop rax
    rax = v15479;

    // 0x18039025e: pop rbx
    rbx = v15435;

    // 0x18039025f: pop rax
    rax = v15637;

    // 0x1803901b4: pop rax
    rax = v15764;

    // 0x18177b750: mov rax, qword ptr [r12]
    rax = v16191;

    // 0x180726526: mov rbp, rsp
    rbp = v16284;

    // 0x180726530: mov rcx, qword ptr [r12 + 0x170]
    rcx = v15925;

    // 0x18072653f: mov rdx, rax
    rdx = v16308;

    // 0x180726542: mov r8, rax
    r8 = v16308;

    // 0x180726545: sub rdx, rcx
    rdx = v16310;

    // 0x180726548: mov r15, qword ptr [r12 + 0x198]
    r15 = v16245;

    // 0x180726577: mov rbx, rsi
    rbx = v16360;

    // 0x180726593: imul rdx, rax
    rdx = v16314;

    // 0x18072659b: mov rdx, rcx
    rdx = v16306;

    // 0x1807265aa: mov rcx, rdx
    rcx = v16404;

    // 0x1807265ad: mov rdi, rdx
    rdi = v16404;

    // 0x1807265c3: mov rsi, rcx
    rsi = v16456;

    // 0x1807265ca: or r9, rsi
    r9 = v16410;

    // 0x1807265cd: mov rsi, rdi
    rsi = v16419;

    // 0x1807265f5: or r9, rdi
    r9 = v16529;

    // 0x1807265f8: mov r10, r9
    r10 = v16536;

    // 0x18072660c: mov r11, qword ptr [r12 + 8]
    r11 = v15401;

    // 0x180726611: mov rcx, r8
    rcx = v16312;

    // 0x180726614: sub rcx, r11
    rcx = t195;

    // 0x180726617: mov rdx, rcx
    rdx = v16569;

    // 0x18072661a: sub rdx, r9
    rdx = t196;

    // 0x180726627: add rsi, rdx
    rsi = t197;

    // 0x18072662a: imul rsi, rax
    rsi = v16589;

    // 0x18072662e: add r9, r11
    r9 = t198;

    // 0x180726631: add r9, rsi
    r9 = t199;

    // 0x180726645: mov rdx, rcx
    rdx = v16569;

    // 0x180726648: sub rdx, r9
    rdx = t200;

    // 0x180726655: add rsi, rdx
    rsi = t201;

    // 0x180726658: imul rsi, rax
    rsi = v16649;

    // 0x18072665c: add r9, r11
    r9 = t202;

    // 0x18072665f: add r9, rsi
    r9 = t203;

    // 0x180726666: mov rdx, r8
    rdx = v16312;

    // 0x18072666c: imul rdx, rax
    rdx = v16690;

    // 0x180726674: mov rdx, rax
    rdx = v16387;

    // 0x180726677: imul rdx, rcx
    rdx = v16569;

    // 0x1807266c1: mov r9, qword ptr [r12 + 0xf0]
    r9 = v15761;

    // 0x1807266c9: mov rdx, r8
    rdx = v16312;

    // 0x1807266cc: sub rdx, r9
    rdx = t204;

    // 0x1807266cf: mov rsi, rdx
    rsi = v16810;

    // 0x1807266d2: sub rsi, r10
    rsi = t205;

    // 0x1807266df: add rdi, rsi
    rdi = t206;

    // 0x1807266e2: imul rdi, rax
    rdi = v16830;

    // 0x1807266e6: add r10, r9
    r10 = t207;

    // 0x1807266e9: add r10, rdi
    r10 = t208;

    // 0x180726700: mov rsi, rcx
    rsi = v16569;

    // 0x180726703: sub rsi, r10
    rsi = t209;

    // 0x180726710: add rdi, rsi
    rdi = t210;

    // 0x180726713: imul rdi, rax
    rdi = v16890;

    // 0x180726717: add r10, r11
    r10 = t211;

    // 0x180726721: add r10, rdi
    r10 = t212;

    // 0x180726738: mov rsi, rdx
    rsi = v16810;

    // 0x18072673b: sub rsi, r10
    rsi = t213;

    // 0x180726748: add rdi, rsi
    rdi = t214;

    // 0x18072674b: imul rdi, rax
    rdi = v16961;

    // 0x18072674f: add r10, r9
    r10 = t215;

    // 0x180726752: add r10, rdi
    r10 = t216;

    // 0x180726769: sub rcx, rdi
    rcx = t217;

    // 0x180726776: add rsi, rcx
    rsi = t218;

    // 0x180726779: imul rsi, rax
    rsi = v17019;

    // 0x18072677d: add rdi, r11
    rdi = t219;

    // 0x180726780: add rdi, rsi
    rdi = t220;

    // 0x180726797: sub rdx, rsi
    rdx = t221;

    // 0x1807267a4: add rcx, rdx
    rcx = t222;

    // 0x1807267a7: imul rcx, rax
    rcx = v17077;

    // 0x1807267ab: mov rdi, r9
    rdi = v16806;

    // 0x1807267b5: add rsi, r9
    rsi = t223;

    // 0x1807267b8: add rsi, rcx
    rsi = t224;

    // 0x1807267ed: mov rsi, rcx
    rsi = v17176;

    // 0x1807267f4: mov r9, r12
    r9 = v16187;

    // 0x1807267fe: mov rax, qword ptr [r12 + 0xc0]
    rax = v15912;

    // 0x180726833: sub rdi, r8
    rdi = t225;

    // 0x180726836: add rdi, rcx
    rdi = t226;

    // 0x18072683d: sub rdi, rdx
    rdi = v17258;

    // 0x18072684a: add rsi, rdi
    rsi = t227;

    // 0x180726851: mov r12, rbx
    r12 = v16362;

    // 0x180726858: add rsi, rdx
    rsi = v17266;

    // 0x18072686b: mov rdx, qword ptr [r9 + 0x120]
    rdx = v15443;

    // 0x18072687c: mov r8, rdx
    r8 = v17330;

    // 0x18072687f: xor r8, rax
    r8 = t228;

    // 0x180726882: imul r8, rax
    r8 = t229;

    // 0x180726886: mov rcx, r8
    rcx = v17343;

    // 0x180726889: shr rcx, 0x3c
    rcx = t230;

    // 0x18072688d: mov r9, r8
    r9 = v17343;

    // 0x180726890: shr r9, 0x20
    r9 = t231;

    // 0x180726894: shr r9, cl
    r9 = t232;

    // 0x1807268a4: xor r9, r8
    r9 = t233;

    // 0x1807268a7: imul r9, rax
    r9 = t234;

    // 0x1807268b5: mov r8, rdx
    r8 = v17330;

    // 0x1807268b8: xor r8, rbx
    r8 = t235;

    // 0x1807268bb: imul r8, rbx
    r8 = t236;

    // 0x1807268bf: mov rcx, r8
    rcx = v17404;

    // 0x1807268c2: shr rcx, 0x3c
    rcx = t237;

    // 0x1807268c6: mov rax, r8
    rax = v17404;

    // 0x1807268c9: shr rax, 0x20
    rax = t238;

    // 0x1807268cd: shr rax, cl
    rax = t239;

    // 0x1807268da: mov r14, rdx
    r14 = v17330;

    // 0x1807268dd: xor r14, r11
    r14 = t240;

    // 0x1807268e0: imul r14, r11
    r14 = t241;

    // 0x1807268e4: mov rcx, r14
    rcx = v17444;

    // 0x1807268e7: shr rcx, 0x3c
    rcx = t242;

    // 0x1807268eb: mov rdi, r14
    rdi = v17444;

    // 0x1807268ee: shr rdi, 0x20
    rdi = t243;

    // 0x1807268f2: shr rdi, cl
    rdi = t244;

    // 0x1807268f5: xor rax, r8
    rax = t245;

    // 0x1807268f8: imul rax, rbx
    rax = t246;

    // 0x1807268fc: xor rdi, r14
    rdi = t247;

    // 0x1807268ff: imul rdi, r11
    rdi = t248;

    // 0x180726903: lea rcx, [rsi + rbp]
    rcx = v16296;

    // 0x18072692a: mov r8, r10
    r8 = v17374;

    // 0x180726938: mov r10, qword ptr [rbp - 0x90]
    r10 = v16187;

    // 0x18072693f: mov rsi, qword ptr [r10 + 0xb8]
    rsi = v15427;

    // 0x180726946: mov rcx, rsi
    rcx = v17569;

    // 0x180726949: mov r12, rsi
    r12 = v17569;

    // 0x180726953: sub rcx, rsi
    rcx = t249;

    // 0x180726956: sub rcx, r8
    rcx = v17577;

    // 0x18072696e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v16404;

    // 0x18072697d: mov rsi, qword ptr [r10 + 0xa0]
    rsi = v15423;

    // 0x180726988: sub rcx, rsi
    rcx = t250;

    // 0x18072698f: add rcx, rsi
    rcx = v17627;

    // 0x180726999: mov rcx, rax
    rcx = v17480;

    // 0x18072699c: xor rcx, r9
    rcx = t251;

    // 0x1807269b0: add rax, rcx
    rax = t252;

    // 0x1807269b3: xor rdi, r9
    rdi = t253;

    // 0x1807269c2: xor r8, rdi
    r8 = t254;

    // 0x1807269c5: setne cl
    rcx = t255;

    // 0x1807269d9: mov r11, rdx
    r11 = v17330;

    // 0x1807269dc: xor r11, rdi
    r11 = t256;

    // 0x1807269df: imul r11, rdi
    r11 = t257;

    // 0x1807269e3: mov rcx, r11
    rcx = v17748;

    // 0x1807269e6: shr rcx, 0x3c
    rcx = t258;

    // 0x1807269ea: mov r14, r11
    r14 = v17748;

    // 0x1807269ed: shr r14, 0x20
    r14 = t259;

    // 0x1807269f1: shr r14, cl
    r14 = t260;

    // 0x1807269f4: xor r14, r11
    r14 = t261;

    // 0x1807269f7: imul r14, rdi
    r14 = t262;

    // 0x1807269fb: xor r14, r9
    r14 = t263;

    // 0x180726a0a: xor rcx, r14
    rcx = t264;

    // 0x180726a0d: setne sil
    rsi = t265;

    // 0x180726a1a: or rcx, r8
    rcx = t266;

    // 0x180726a1d: sete dil
    rdi = t267;

    // 0x180726a2b: xor rdx, r8
    rdx = t268;

    // 0x180726a2e: imul rdx, r8
    rdx = t269;

    // 0x180726a32: mov rcx, rdx
    rcx = v17849;

    // 0x180726a35: shr rcx, 0x3c
    rcx = t270;

    // 0x180726a39: mov r11, rdx
    r11 = v17849;

    // 0x180726a3c: shr r11, 0x20
    r11 = t271;

    // 0x180726a40: shr r11, cl
    r11 = t272;

    // 0x180726a43: xor r11, rdx
    r11 = t273;

    // 0x180726a46: imul r11, r8
    r11 = t274;

    // 0x180726a4a: xor r11, r9
    r11 = t275;

    // 0x180726a5e: setne sil
    rsi = t276;

    // 0x180726a69: sete dl
    rdx = t277;

    // 0x180726a6c: mov rsi, rdx
    rsi = v17933;

    // 0x180726a79: mov r9, rbx
    r9 = v17610;

    // 0x180726a7c: xor r9, rdx
    r9 = v17937;

    // 0x180726a83: mov rcx, r9
    rcx = v17948;

    // 0x180726a8a: mov r8, r9
    r8 = v17948;

    // 0x180726a94: and esi, edi
    rsi = t278;

    // 0x180726aae: mov r9, rbx
    r9 = v17610;

    // 0x180726ab1: xor r9, rdi
    r9 = v18007;

    // 0x180726ab8: mov rcx, r9
    rcx = v18018;

    // 0x180726abf: mov rdx, r9
    rdx = v18018;

    // 0x180726aea: mov r9, rbx
    r9 = v17610;

    // 0x180726aed: xor r9, r8
    r9 = v18074;

    // 0x180726af4: mov rcx, r9
    rcx = v18085;

    // 0x180726afb: mov r11, r9
    r11 = v18085;

    // 0x180726b1c: imul rax, rsi
    rax = t279;

    // 0x180726b2e: mov r10, qword ptr [rbp - 0x10]
    r10 = v17176;

    // 0x180726b46: sub r8, rax
    r8 = t280;

    // 0x180726b5e: mov r11, rbx
    r11 = v17610;

    // 0x180726b61: xor r11, r9
    r11 = v18203;

    // 0x180726b68: mov rcx, r11
    rcx = v18214;

    // 0x180726b6f: mov r14, r11
    r14 = v18214;

    // 0x180726b99: mov r11, rsi
    r11 = v18285;

    // 0x180726baa: mov r9, rbx
    r9 = v17610;

    // 0x180726bad: xor r9, rdi
    r9 = v18291;

    // 0x180726bb4: mov rcx, r9
    rcx = v18302;

    // 0x180726bbb: mov r10, r9
    r10 = v18302;

    // 0x180726be0: add r8, rax
    r8 = v18141;

    // 0x180726be3: mov rax, r10
    rax = v18360;

    // 0x180726be6: sub rax, r8
    rax = t281;

    // 0x180726bf3: add r14, rax
    r14 = t282;

    // 0x180726bfa: add r14, r8
    r14 = v18378;

    // 0x180726c07: mov rax, rbx
    rax = v17610;

    // 0x180726c0a: xor rax, rsi
    rax = v18418;

    // 0x180726c11: mov rcx, rax
    rcx = v18429;

    // 0x180726c18: mov rdx, rax
    rdx = v18429;

    // 0x180726c2f: mov r9, rbx
    r9 = v17610;

    // 0x180726c32: xor r9, r8
    r9 = v18465;

    // 0x180726c39: mov rcx, r9
    rcx = v18476;

    // 0x180726c40: mov rax, r9
    rax = v18476;

    // 0x180726c62: mov r8, rbx
    r8 = v17610;

    // 0x180726c65: xor r8, rsi
    r8 = v18527;

    // 0x180726c6c: mov rcx, r8
    rcx = v18538;

    // 0x180726c73: mov r9, r8
    r9 = v18538;

    // 0x180726c8a: mov rdx, rcx
    rdx = v18569;

    // 0x180726cac: mov rdi, qword ptr [rbp - 0x18]
    rdi = v16362;

    // 0x180726cb2: mov r10, r15
    r10 = v16322;

    // 0x180726cc9: sub r13, r14
    r13 = t283;

    // 0x180726cda: mov rcx, rdx
    rcx = v18576;

    // 0x180726ced: mov r9, rbx
    r9 = v17610;

    // 0x180726cf0: xor r9, rsi
    r9 = v18689;

    // 0x180726cf7: mov rcx, r9
    rcx = v18700;

    // 0x180726cfe: mov r11, r9
    r11 = v18700;

    // 0x180726d47: mov rsi, rbx
    rsi = v17610;

    // 0x180726d4a: xor rsi, rdx
    rsi = v18798;

    // 0x180726d51: mov rcx, rsi
    rcx = v18809;

    // 0x180726d58: mov r11, rsi
    r11 = v18809;

    // 0x180726d73: mov rax, r11
    rax = v18849;

    // 0x180726d76: sub rax, r14
    rax = t284;

    // 0x180726d79: sub rax, r13
    rax = v18869;

    // 0x180726d86: add rdi, rax
    rdi = t285;

    // 0x180726d93: mov r8, r12
    r8 = v17573;

    // 0x180726d96: mov rax, r12
    rax = v17573;

    // 0x180726d99: xor rax, rdx
    rax = t286;

    // 0x180726d9c: imul rax, rdx
    rax = t287;

    // 0x180726da0: mov rcx, rax
    rcx = v18908;

    // 0x180726da3: shr rcx, 0x3c
    rcx = t288;

    // 0x180726da7: mov r11, rax
    r11 = v18908;

    // 0x180726daa: shr r11, 0x20
    r11 = t289;

    // 0x180726dae: shr r11, cl
    r11 = t290;

    // 0x180726db1: xor r11, rax
    r11 = t291;

    // 0x180726dbe: mov r15, r12
    r15 = v17573;

    // 0x180726dc1: xor r15, rbx
    r15 = t292;

    // 0x180726dc4: imul r15, rbx
    r15 = t293;

    // 0x180726dc8: mov rcx, r15
    rcx = v18955;

    // 0x180726dcb: shr rcx, 0x3c
    rcx = t294;

    // 0x180726dcf: mov rax, r15
    rax = v18955;

    // 0x180726dd2: shr rax, 0x20
    rax = t295;

    // 0x180726dd6: shr rax, cl
    rax = t296;

    // 0x180726dd9: imul r11, rdx
    r11 = t297;

    // 0x180726ddd: xor rax, r15
    rax = t298;

    // 0x180726de0: imul rax, rbx
    rax = t299;

    // 0x180726df5: add rbx, r14
    rbx = v18410;

    // 0x180726e02: sub rdx, rbx
    rdx = t300;

    // 0x180726e10: xor r11, rax
    r11 = t301;

    // 0x180726e2e: mov r15, r12
    r15 = v17573;

    // 0x180726e31: xor r15, r11
    r15 = t302;

    // 0x180726e34: imul r15, r11
    r15 = t303;

    // 0x180726e38: mov rcx, r15
    rcx = v19081;

    // 0x180726e3b: shr rcx, 0x3c
    rcx = t304;

    // 0x180726e3f: mov r12, r15
    r12 = v19081;

    // 0x180726e42: shr r12, 0x20
    r12 = t305;

    // 0x180726e46: shr r12, cl
    r12 = t306;

    // 0x180726e49: mov r9, qword ptr [rbp - 0x90]
    r9 = v16187;

    // 0x180726e50: mov rcx, qword ptr [r9]
    rcx = v16224;

    // 0x180726e5a: mov rcx, qword ptr [r9 + 0x38]
    rcx = v15407;

    // 0x180726e62: mov rcx, qword ptr [r9 + 0x50]
    rcx = v15748;

    // 0x180726e6d: mov rcx, qword ptr [r9 + 0x78]
    rcx = v15527;

    // 0x180726e78: mov rcx, qword ptr [r9 + 0x80]
    rcx = v15514;

    // 0x180726e86: mov rcx, qword ptr [r9 + 0x88]
    rcx = v15419;

    // 0x180726e94: mov rcx, qword ptr [r9 + 0xc8]
    rcx = v15429;

    // 0x180726ea2: mov rcx, qword ptr [r9 + 0xf8]
    rcx = v15437;

    // 0x180726eb0: mov rcx, qword ptr [r9 + 0x178]
    rcx = v15457;

    // 0x180726eda: mov rcx, qword ptr [r9 + 0x190]
    rcx = v15461;

    // 0x180726ee8: mov r10, qword ptr [rbp - 0x40]
    r10 = v16404;

    // 0x180726eec: mov rcx, qword ptr [rbp - 0x20]
    rcx = v16389;

    // 0x180726ef4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v16536;

    // 0x180726ef8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v16698;

    // 0x180726f00: mov rsi, r10
    rsi = v19268;

    // 0x180726f03: xor r12, r15
    r12 = t307;

    // 0x180726f06: imul r12, r11
    r12 = t308;

    // 0x180726f0a: xor r12, rax
    r12 = t309;

    // 0x180726f28: mov r11, r8
    r11 = v18897;

    // 0x180726f2b: xor r11, r10
    r11 = t310;

    // 0x180726f2e: imul r11, r10
    r11 = t311;

    // 0x180726f32: mov rcx, r11
    rcx = v19343;

    // 0x180726f35: shr rcx, 0x3c
    rcx = t312;

    // 0x180726f39: mov r15, r11
    r15 = v19343;

    // 0x180726f3c: shr r15, 0x20
    r15 = t313;

    // 0x180726f40: shr r15, cl
    r15 = t314;

    // 0x180726f4d: mov r9, qword ptr [rbp - 0x80]
    r9 = v16609;

    // 0x180726f55: xor r15, r11
    r15 = t315;

    // 0x180726f58: imul r15, r10
    r15 = t316;

    // 0x180726f5c: xor r15, rax
    r15 = t317;

    // 0x180726f6c: sete sil
    rsi = t318;

    // 0x180726f85: mov r11, r8
    r11 = v18897;

    // 0x180726f88: xor r11, r10
    r11 = t319;

    // 0x180726f8b: imul r11, r10
    r11 = t320;

    // 0x180726f8f: mov rcx, r11
    rcx = v19443;

    // 0x180726f92: shr rcx, 0x3c
    rcx = t321;

    // 0x180726f96: mov r9, r11
    r9 = v19443;

    // 0x180726f99: shr r9, 0x20
    r9 = t322;

    // 0x180726f9d: shr r9, cl
    r9 = t323;

    // 0x180726faa: mov r12, qword ptr [rbp - 0x38]
    r12 = v16669;

    // 0x180726fb2: xor r9, r11
    r9 = t324;

    // 0x180726fb5: imul r9, r10
    r9 = t325;

    // 0x180726fb9: xor r9, rax
    r9 = t326;

    // 0x180726fc0: mov rax, r9
    rax = v19498;

    // 0x180726fc3: sub rax, r14
    rax = t327;

    // 0x180726fc6: sub rax, r13
    rax = v19518;

    // 0x180726fc9: sub rax, rdi
    rax = v19526;

    // 0x180726fcc: sub rax, rdx
    rax = v19534;

    // 0x180726fd9: add rcx, rax
    rcx = t328;

    // 0x180726fdc: add rbx, qword ptr [rbp - 0xd8]
    rbx = t329;

    // 0x180726fe3: add rbx, rdx
    rbx = v19560;

    // 0x180726ff0: add rdx, rbx
    rdx = t330;

    // 0x180726ff3: mov al, byte ptr [rbp - 0x30]
    rax = t331;

    // 0x180726ff6: and al, byte ptr [rbp - 1]
    rax = t332;

    // 0x180726ff9: and al, sil
    rax = t333;

    // 0x180726ffc: movzx eax, al
    rax = t334;

    // 0x180727009: mov rdi, rax
    rdi = v19606;

    // 0x180727010: add rdx, rcx
    rdx = v19578;

    // 0x180727035: xor rax, qword ptr [rbp - 0x68]
    rax = t335;

    // 0x180727039: mov r8, qword ptr [rbp - 0x48]
    r8 = v18756;

    // 0x180727041: mov r9, qword ptr [rbp - 0x10]
    r9 = v19125;

    // 0x180727045: mov rcx, r9
    rcx = v19684;

    // 0x180727048: sub rcx, rax
    rcx = t336;

    // 0x180727058: mov bl, byte ptr [rbp - 0x28]
    rbx = t337;

    // 0x180727069: movsd xmm1, qword ptr [rbp - 0xf8]
    zmm1 = 0xffffffffffffffff;

    // 0x180727071: movlhps xmm0, xmm1
    zmm0 = 0xffffffffffffffff85d191438e3801a8;

    // 0x180727074: mov rsi, qword ptr [rbp - 0x78]
    rsi = v16715;

    // 0x180727078: mov r8, qword ptr [rbp - 0xa0]
    r8 = v16565;

    // 0x180727084: setne sil
    rsi = t338;

    // 0x180727088: or sil, bl
    rsi = t338;

    // 0x18072708b: and sil, dl
    rsi = t338;

    // 0x180727092: mov rdx, qword ptr [rbp - 0x18]
    rdx = v19032;

    // 0x1807270a0: imul rcx, rdx
    rcx = v19688;

    // 0x1807270b2: sub rdx, rax
    rdx = t336;

    // 0x1807270b5: add rax, rcx
    rax = t339;

    // 0x1807270b8: sub rdx, rcx
    rdx = t340;

    // 0x1807270bf: add rdx, rax
    rdx = v19823;

    // 0x180727102: mov rcx, r8
    rcx = v19742;

    // 0x180727105: sub rcx, qword ptr [rbp - 0xc8]
    rcx = v19929;

    // 0x18072710c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v18780;

    // 0x180727113: or rsi, qword ptr [rbp - 0xf0]
    rsi = v18661;

    // 0x180727145: mov r12, rdi
    r12 = v19866;

    // 0x180727173: mov rcx, qword ptr [rbp - 0x88]
    rcx = v16850;

    // 0x1807271fb: mov r15, qword ptr [rbp - 0x190]
    r15 = v16921;

    // 0x180727202: mov r11, qword ptr [rbp - 0x118]
    r11 = v20090;

    // 0x180727218: or r14, rax
    r14 = v20013;

    // 0x18072721b: mov rax, qword ptr [rbp - 0x10]
    rax = v19125;

    // 0x180727291: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v16981;

    // 0x180727298: mov rcx, qword ptr [rcx + r8]
    rcx = v20293;

    // 0x1807272a9: mov r13, qword ptr [rbp - 0x198]
    r13 = v17039;

    // 0x1807272e0: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v17110;

    // 0x1807272e7: mov rsi, qword ptr [rax + rsi]
    rsi = v20504;

    // 0x1807272eb: mov rax, qword ptr [rbp - 0x170]
    rax = v17497;

    // 0x1807272f2: mov r11, qword ptr [rbp - 0x168]
    r11 = v17535;

    // 0x1807272f9: mov rax, qword ptr [r11 + rax]
    rax = v20504;

    // 0x18072732f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v19151;

    // 0x180727336: sub rdx, rcx
    rdx = v20680;

    // 0x180727339: add rdx, rdi
    rdx = v20696;

    // 0x18072733c: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v19959;

    // 0x180727343: sub rdx, rdi
    rdx = v20704;

    // 0x180727346: mov r13, qword ptr [rbp - 0x18]
    r13 = v19032;

    // 0x18072734e: add rdx, rdi
    rdx = v20712;

    // 0x180727351: add rcx, rdx
    rcx = v20728;

    // 0x18072735c: add rdx, rcx
    rdx = v20736;

    // 0x18072735f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v16322;

    // 0x180727386: mov r9, rsi
    r9 = v20590;

    // 0x18072738d: mov r8, rax
    r8 = v20596;

    // 0x1807273b9: or rdi, r11
    rdi = v20898;

    // 0x1807273cc: mov r15, rax
    r15 = v20596;

    // 0x1807273e4: mov r14, qword ptr [rbp - 0x188]
    r14 = v17552;

    // 0x1807273eb: add r11, r14
    r11 = v20975;

    // 0x180727437: or rdi, r11
    rdi = v21100;

    // 0x18072743d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v19164;

    // 0x180727444: sub rdi, rsi
    rdi = v21114;

    // 0x180727447: mov r10, qword ptr [rbp - 0x28]
    r10 = v19941;

    // 0x18072746b: add rsi, rdi
    rsi = v21133;

    // 0x18072746e: sub r8, rdi
    r8 = v21139;

    // 0x180727471: sub rcx, rdi
    rcx = v21145;

    // 0x180727474: mov r14, r13
    r14 = v20722;

    // 0x18072747b: add rsi, r8
    rsi = v21175;

    // 0x18072747e: sub rcx, r8
    rcx = v21165;

    // 0x180727481: mov r15, qword ptr [rbp - 0x20]
    r15 = v19606;

    // 0x180727489: add rcx, rsi
    rcx = v21179;

    // 0x180727496: mov r8, qword ptr [rbp - 0x130]
    r8 = v19177;

    // 0x1807274a5: add r13, r8
    r13 = v21211;

    // 0x1807274a8: mov r12, qword ptr [rbp - 0x40]
    r12 = v16404;

    // 0x1807274ac: mov r8, qword ptr [rbp - 0x138]
    r8 = v19190;

    // 0x1807274b3: sub r8, r12
    r8 = v21231;

    // 0x1807274b6: mov rsi, qword ptr [rbp - 0x58]
    rsi = v19792;

    // 0x1807274ba: or rsi, r15
    rsi = v21241;

    // 0x1807274c1: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v17811;

    // 0x1807274c8: or rbx, qword ptr [rbp - 0xe0]
    rbx = v21254;

    // 0x1807274cf: or rbx, qword ptr [rbp - 0x1a8]
    rbx = t341;

    // 0x1807274d6: or rbx, qword ptr [rbp - 0x1c0]
    rbx = t342;

    // 0x1807274eb: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v16806;

    // 0x1807274f2: imul r9, r11
    r9 = t343;

    // 0x1807274f6: or rbx, qword ptr [rbp - 0xb0]
    rbx = v21270;

    // 0x1807274fd: or rbx, r10
    rbx = v21287;

    // 0x180727500: imul rbx, r11
    rbx = t344;

    // 0x180727512: imul r8, rbx
    r8 = t345;

    // 0x180727516: add r8, r9
    r8 = t346;

    // 0x180727519: imul r10, r11
    r10 = t347;

    // 0x18072751d: add r10, qword ptr [rbp - 0x128]
    r10 = t348;

    // 0x180727524: imul rbx, rdi
    rbx = t349;

    // 0x180727532: imul rdi, r11
    rdi = t350;

    // 0x180727536: add r10, rbx
    r10 = t351;

    // 0x180727539: add rdi, rbx
    rdi = t352;

    // 0x180727540: add r8, r10
    r8 = v21313;

    // 0x180727543: sub rdi, r10
    rdi = v21351;

    // 0x18072754a: add rdi, r8
    rdi = v21363;

    // 0x180727557: mov r9, qword ptr [rbp - 0x140]
    r9 = v19203;

    // 0x180727566: add r8, r9
    r8 = v21393;

    // 0x180727596: add rsi, r12
    rsi = v21229;

    // 0x1807275ab: mov r11, qword ptr [rbp - 0x1e0]
    r11 = v17593;

    // 0x1807275b2: mov r15, qword ptr [rbp - 0x1d8]
    r15 = v17652;

    // 0x1807275b9: mov r14, qword ptr [rbp - 0x10]
    r14 = v20979;

    // 0x1807275c7: mov r14, r11
    r14 = v21540;

    // 0x1807275ce: or r9, r14
    r9 = v21472;

    // 0x1807275f1: mov r12, qword ptr [rbp - 0x90]
    r12 = v16187;

    // 0x1807275f8: mov rax, qword ptr [rbp - 0x38]
    rax = v19630;

    // 0x180727600: mov rax, qword ptr [rbp - 0x60]
    rax = v19843;

    // 0x18072764f: or rax, rcx
    rax = v21727;

    // 0x180727652: mov rcx, qword ptr [rbp - 0x200]
    rcx = v17146;

    // 0x180727659: or rcx, qword ptr [rbp - 0x68]
    rcx = v21758;

    // 0x18072765d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v18331;

    // 0x180727664: or rcx, r9
    rcx = v21760;

    // 0x180727667: or rcx, qword ptr [rbp - 0x28]
    rcx = v21769;

    // 0x18072766b: mov rsi, rcx
    rsi = v21776;

    // 0x180727678: mov rdx, qword ptr [rbp - 0x40]
    rdx = v16404;

    // 0x180727683: imul rdx, rsi
    rdx = v21793;

    // 0x18072768a: mov rax, qword ptr [rbp - 0x1f0]
    rax = v17612;

    // 0x180727691: sub rax, rdx
    rax = v21813;

    // 0x180727699: sub rcx, rdx
    rcx = v21789;

    // 0x18072769c: add rdx, rax
    rdx = v21823;

    // 0x18072769f: sub rcx, rax
    rcx = v21827;

    // 0x1807276a2: mov r13, qword ptr [rbp - 0x20]
    r13 = v19606;

    // 0x1807276aa: add rcx, rdx
    rcx = v21835;

    // 0x1807276bf: mov rcx, qword ptr [rbp - 0x148]
    rcx = v19216;

    // 0x1807276c6: imul rax, rcx
    rax = t353;

    // 0x1807276ce: add rax, rcx
    rax = v21878;

    // 0x1807276d9: mov rsi, qword ptr [rbp - 0x150]
    rsi = v19242;

    // 0x1807276f1: mov rdx, qword ptr [rbp - 0x158]
    rdx = v19229;

    // 0x18072770b: mov rsi, rdx
    rsi = v21939;

    // 0x18072770e: mov al, byte ptr [rbp - 1]
    rax = t354;

    // 0x180727711: and al, byte ptr [rbp - 0x70]
    rax = t355;

    // 0x180727714: and al, byte ptr [rbp - 0x30]
    rax = t356;

    // 0x180727717: movzx eax, al
    rax = t357;

    // 0x18072771a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v16322;

    // 0x180727721: or eax, edi
    rax = t358;

    // 0x180727733: imul rcx, rdx
    rcx = v21931;

    // 0x18072775f: mov rcx, qword ptr [rbp - 0x160]
    rcx = v19255;

    // 0x18072776e: add rax, rcx
    rax = v22043;

    // 0x180727783: add r10, qword ptr [rbp - 0x1f8]
    r10 = t359;

    // 0x18072778a: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v17978;

    // 0x180727791: imul r10, r8
    r10 = t360;

    // 0x180727795: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v18360;

    // 0x18072779c: sub rdx, r10
    rdx = t361;

    // 0x1807277a9: add rcx, rdx
    rcx = t362;

    // 0x1807277b0: lea rsi, [r10 + rcx]
    rsi = v22084;

    // 0x1807277b4: mov r9, qword ptr [rbp - 0x180]
    r9 = v18849;

    // 0x1807277bb: sub r9, rsi
    r9 = t363;

    // 0x1807277c8: add rdx, r9
    rdx = t364;

    // 0x1807277d8: mov r15, qword ptr [rbp - 0xd8]
    r15 = v19112;

    // 0x1807277df: add r10, r15
    r10 = t365;

    // 0x1807277e2: lea r11, [rsi + r15]
    r11 = t366;

    // 0x1807277e6: mov rbx, qword ptr [rbp - 0x178]
    rbx = v19138;

    // 0x1807277fa: imul rdi, r8
    rdi = t367;

    // 0x180727808: imul r8, r14
    r8 = t368;

    // 0x18072780c: add r8, rbx
    r8 = t369;

    // 0x18072780f: sub rbx, r11
    rbx = t370;

    // 0x180727812: add rbx, r9
    rbx = t371;

    // 0x180727815: mov r11, qword ptr [rbp - 0xe8]
    r11 = v18780;

    // 0x180727820: sub rbx, rdx
    rbx = v22193;

    // 0x18072782d: add r9, rbx
    r9 = t372;

    // 0x180727830: mov rax, qword ptr [rbp - 0x80]
    rax = v19498;

    // 0x180727834: sub rax, rsi
    rax = t373;

    // 0x180727837: mov rbx, qword ptr [rbp - 0x18]
    rbx = v19032;

    // 0x18072783f: sub rax, rdx
    rax = v22227;

    // 0x180727842: sub rax, r9
    rax = v22241;

    // 0x18072784f: add rsi, rax
    rsi = t374;

    // 0x180727852: add r10, rcx
    r10 = v22145;

    // 0x180727855: add r10, rdx
    r10 = v22267;

    // 0x180727858: add r10, r9
    r10 = v22275;

    // 0x180727865: add rcx, r10
    rcx = t375;

    // 0x18072786c: add rcx, rsi
    rcx = v22293;

    // 0x180727896: add rax, rdi
    rax = t376;

    // 0x1807278a1: sub rdi, rax
    rdi = v22167;

    // 0x1807278ae: add rcx, rdi
    rcx = t377;

    // 0x1807278b9: sub rdi, rcx
    rdi = v22359;

    // 0x1807278c6: add rdx, rdi
    rdx = t378;

    // 0x1807278d1: sub rdi, rdx
    rdi = v22381;

    // 0x1807278de: add rsi, rdi
    rsi = t379;

    // 0x1807278e5: sub rdi, rsi
    rdi = v22403;

    // 0x1807278f2: add r9, rdi
    r9 = t380;

    // 0x1807278f9: sub rdi, r9
    rdi = v22425;

    // 0x1807278fc: add rdi, r14
    rdi = t381;

    // 0x180727903: add r8, rax
    r8 = v22177;

    // 0x180727906: add r8, rcx
    r8 = v22467;

    // 0x180727909: add r8, rdx
    r8 = v22475;

    // 0x18072790c: add r8, rsi
    r8 = v22483;

    // 0x18072790f: add r8, r9
    r8 = v22491;

    // 0x180727912: add r8, rdi
    r8 = v22499;

    // 0x18072791f: add rax, r8
    rax = t382;

    // 0x180727922: add rax, qword ptr [rbp - 0x38]
    rax = t383;

    // 0x18072792d: pop rbp
    rbp = v15457;

    // 0x180f8617d: mov rbp, rsp
    rbp = v22546;

    // 0x180f86180: sub rsp, 0x368
    rsp = 0x7fff001feac8;

    // 0x180f86187: mov rax, qword ptr [r12]
    rax = v21625;

    // 0x180f86192: mov rax, qword ptr [r12 + 8]
    rax = v15401;

    // 0x180f8619e: mov rax, qword ptr [r12 + 0x38]
    rax = v21638;

    // 0x180f861aa: mov rax, qword ptr [r12 + 0x50]
    rax = v15748;

    // 0x180f861b6: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v21383;

    // 0x180f861c5: mov r9, qword ptr [r12 + 0x198]
    r9 = v22305;

    // 0x180f861d7: xor rax, r9
    rax = t384;

    // 0x180f861fe: seta r8b
    r8 = t385;

    // 0x180f86209: mov rcx, rdx
    rcx = v22677;

    // 0x180f8620c: mov rdi, rdx
    rdi = v22677;

    // 0x180f8620f: sub rcx, rsi
    rcx = t386;

    // 0x180f86212: sub rcx, rax
    rcx = t387;

    // 0x180f8621f: add rdx, rcx
    rdx = t388;

    // 0x180f86222: mov rcx, qword ptr [r12 + 0x80]
    rcx = v21201;

    // 0x180f86231: imul rdx, r8
    rdx = t389;

    // 0x180f86235: add rax, rsi
    rax = t390;

    // 0x180f86238: add rax, rdx
    rax = t391;

    // 0x180f86242: mov rcx, qword ptr [r12 + 0x88]
    rcx = v21221;

    // 0x180f86251: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v15423;

    // 0x180f86260: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v15427;

    // 0x180f8626c: mov r11, qword ptr [r12 + 0xc0]
    r11 = v15912;

    // 0x180f86274: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v21479;

    // 0x180f86280: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v21403;

    // 0x180f8628f: mov rcx, qword ptr [r12 + 0x120]
    rcx = v15443;

    // 0x180f8629b: mov rcx, qword ptr [r12 + 0x138]
    rcx = v15447;

    // 0x180f862aa: mov rcx, qword ptr [r12 + 0x170]
    rcx = v21857;

    // 0x180f862b9: mov rcx, qword ptr [r12 + 0x190]
    rcx = v22053;

    // 0x180f862d2: mov r15, qword ptr [rcx + rax]
    r15 = v20090;

    // 0x180f862e4: xor rsi, r9
    rsi = t392;

    // 0x180f862e7: mov r12, rdi
    r12 = v22681;

    // 0x180f862ed: mov rax, r12
    rax = v22898;

    // 0x180f862f0: sub rax, rsi
    rax = t393;

    // 0x180f862fd: add rcx, rax
    rcx = t394;

    // 0x180f86304: imul rcx, r8
    rcx = t395;

    // 0x180f86308: add rsi, r11
    rsi = t396;

    // 0x180f86312: add rsi, rcx
    rsi = t397;

    // 0x180f86315: mov rax, rdi
    rax = v22681;

    // 0x180f8631b: imul rax, r8
    rax = t398;

    // 0x180f8631f: mov r8, qword ptr [rax + r15]
    r8 = v20090;

    // 0x180f86334: xor rax, r9
    rax = t399;

    // 0x180f8634b: sub rdx, rax
    rdx = t400;

    // 0x180f8634e: mov rcx, r15
    rcx = v22874;

    // 0x180f86361: mov rdi, r8
    rdi = v22982;

    // 0x180f86367: mov r9, r8
    r9 = v22982;

    // 0x180f8636e: mov r8, r15
    r8 = v22874;

    // 0x180f86392: or r9, rdi
    r9 = v23082;

    // 0x180f8639f: mov r8, r9
    r8 = v23136;

    // 0x180f863a2: xor r8, r14
    r8 = v23143;

    // 0x180f863a9: mov rcx, r8
    rcx = v23154;

    // 0x180f863b0: mov rbx, r8
    rbx = v23154;

    // 0x180f863c4: mov r10, r9
    r10 = v23136;

    // 0x180f863c7: xor r10, rdi
    r10 = v23183;

    // 0x180f863ce: mov rcx, r10
    rcx = v23194;

    // 0x180f863d5: mov r11, r10
    r11 = v23194;

    // 0x180f86407: mov r11, r9
    r11 = v23136;

    // 0x180f86411: xor r9, rdi
    r9 = v23261;

    // 0x180f86418: mov rcx, r9
    rcx = v23283;

    // 0x180f8641f: mov r10, r9
    r10 = v23283;

    // 0x180f86446: or rcx, r8
    rcx = v23254;

    // 0x180f8645e: mov r9, r11
    r9 = v23263;

    // 0x180f86461: xor r9, r8
    r9 = v23377;

    // 0x180f86468: mov rcx, r9
    rcx = v23388;

    // 0x180f8646f: mov r10, r9
    r10 = v23388;

    // 0x180f86476: shr r10, cl
    r10 = v23403;

    // 0x180f864b0: mov r15, r13
    r15 = v23006;

    // 0x180f864b3: lea rcx, [rdx + r13]
    rcx = t401;

    // 0x180f864b7: imul rcx, rsi
    rcx = v23481;

    // 0x180f864bb: mov r9, rsi
    r9 = v23472;

    // 0x180f864be: mov r14, r12
    r14 = v22898;

    // 0x180f864c8: lea rsi, [rdx + r12]
    rsi = t402;

    // 0x180f864cc: sub rsi, rcx
    rsi = t403;

    // 0x180f864cf: mov r12, qword ptr [rbp - 0x28]
    r12 = v22675;

    // 0x180f864d3: imul rsi, r12
    rsi = t404;

    // 0x180f864e4: mov rbx, qword ptr [rbp - 0x10]
    rbx = v22633;

    // 0x180f864eb: seta r8b
    r8 = t405;

    // 0x180f864fd: mov r13, qword ptr [rbp - 0x158]
    r13 = v22833;

    // 0x180f86504: mov r10, r13
    r10 = v23552;

    // 0x180f86507: and r10, r8
    r10 = t406;

    // 0x180f86511: lea rdi, [r13 + 8]
    rdi = t407;

    // 0x180f86515: and rdi, r8
    rdi = t408;

    // 0x180f86518: mov r8, r13
    r8 = v23552;

    // 0x180f8651b: shr r8, 0x21
    r8 = t409;

    // 0x180f86529: adc r8d, 0
    r8 = t410;

    // 0x180f8652d: mov r13, qword ptr [rbp - 0x160]
    r13 = v22792;

    // 0x180f86534: sub rdx, r13
    rdx = t411;

    // 0x180f86537: add rdx, rdi
    rdx = t412;

    // 0x180f8653a: shl r8, 0x21
    r8 = t413;

    // 0x180f8653e: add rdx, r8
    rdx = t414;

    // 0x180f86541: sub rdx, rcx
    rdx = t415;

    // 0x180f86544: add rax, r13
    rax = t416;

    // 0x180f86547: add rax, rcx
    rax = t417;

    // 0x180f8654a: sub rdx, rsi
    rdx = t418;

    // 0x180f8654d: add rax, rsi
    rax = t419;

    // 0x180f86550: mov r11, qword ptr [rbp - 0x58]
    r11 = v23537;

    // 0x180f86554: imul rdx, r11
    rdx = t420;

    // 0x180f86558: add rax, rdx
    rax = t421;

    // 0x180f86565: mov r10, qword ptr [rcx + rax]
    r10 = v15479;

    // 0x180f86573: xor rax, rbx
    rax = t422;

    // 0x180f86580: sub rcx, rax
    rcx = t423;

    // 0x180f86583: lea rdx, [rcx + r15]
    rdx = t424;

    // 0x180f8658e: imul rdx, r9
    rdx = v23730;

    // 0x180f86599: add rcx, r14
    rcx = t425;

    // 0x180f8659c: sub rcx, rdx
    rcx = t426;

    // 0x180f8659f: add rax, r13
    rax = t427;

    // 0x180f865a2: add rax, rdx
    rax = t428;

    // 0x180f865a5: imul rcx, r12
    rcx = t429;

    // 0x180f865a9: add rax, rcx
    rax = t430;

    // 0x180f865b9: add rdx, rdx
    rdx = v23804;

    // 0x180f865bc: movabs rsi, 0x1c753a57c4
    rsi = 0x1c753a57c4;

    // 0x180f865c6: lea rcx, [r10 + rsi]
    rcx = v23819;

    // 0x180f865ca: mov rdi, rcx
    rdi = v23821;

    // 0x180f865cd: sub rcx, rdx
    rcx = v23821;

    // 0x180f865d7: mov r8, r10
    r8 = v23709;

    // 0x180f865da: movabs r12, 0x1fffffffff
    r12 = 0x1fffffffff;

    // 0x180f865ee: and rdi, r12
    rdi = 0x1c753a57c4;

    // 0x180f865f1: mov r8, r10
    r8 = v23709;

    // 0x180f865f4: shr r8, 0x25
    r8 = 0x0;

    // 0x180f865f8: shr r10, 0x24
    r10 = 0x0;

    // 0x180f865fc: mov edx, r10d
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t431;
    *(uint8_t*)0x7fff001fee4e = t432;
    *(uint8_t*)0x7fff001fee4d = t433;
    *(uint8_t*)0x7fff001fee4c = t434;
    *(uint8_t*)0x7fff001fee4b = t435;
    *(uint8_t*)0x7fff001fee4a = t436;
    *(uint8_t*)0x7fff001fee49 = t437;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t438;
    *(uint8_t*)0x7fff001fee7e = t439;
    *(uint8_t*)0x7fff001fee7d = t440;
    *(uint8_t*)0x7fff001fee7c = t441;
    *(uint8_t*)0x7fff001fee7b = t442;
    *(uint8_t*)0x7fff001fee7a = t443;
    *(uint8_t*)0x7fff001fee79 = t444;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t445;
    *(uint8_t*)0x7fff001fee26 = t446;
    *(uint8_t*)0x7fff001fee25 = t447;
    *(uint8_t*)0x7fff001fee24 = t448;
    *(uint8_t*)0x7fff001fee23 = t449;
    *(uint8_t*)0x7fff001fee22 = t450;
    *(uint8_t*)0x7fff001fee21 = t451;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t452;
    *(uint8_t*)0x7fff001feebe = t453;
    *(uint8_t*)0x7fff001feebd = t454;
    *(uint8_t*)0x7fff001feebc = t455;
    *(uint8_t*)0x7fff001feebb = t456;
    *(uint8_t*)0x7fff001feeba = t457;
    *(uint8_t*)0x7fff001feeb9 = t458;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t459;
    *(uint8_t*)0x7fff001feec6 = t460;
    *(uint8_t*)0x7fff001feec5 = t461;
    *(uint8_t*)0x7fff001feec4 = t462;
    *(uint8_t*)0x7fff001feec3 = t463;
    *(uint8_t*)0x7fff001feec2 = t464;
    *(uint8_t*)0x7fff001feec1 = t465;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t466;
    *(uint8_t*)0x7fff001feee6 = t467;
    *(uint8_t*)0x7fff001feee5 = t468;
    *(uint8_t*)0x7fff001feee4 = t469;
    *(uint8_t*)0x7fff001feee3 = t470;
    *(uint8_t*)0x7fff001feee2 = t471;
    *(uint8_t*)0x7fff001feee1 = t472;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t473;
    *(uint8_t*)0x7fff001feefe = t474;
    *(uint8_t*)0x7fff001feefd = t475;
    *(uint8_t*)0x7fff001feefc = t476;
    *(uint8_t*)0x7fff001feefb = t477;
    *(uint8_t*)0x7fff001feefa = t478;
    *(uint8_t*)0x7fff001feef9 = t479;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t480;
    *(uint8_t*)0x7fff001fef0e = t481;
    *(uint8_t*)0x7fff001fef0d = t482;
    *(uint8_t*)0x7fff001fef0c = t483;
    *(uint8_t*)0x7fff001fef0b = t484;
    *(uint8_t*)0x7fff001fef0a = t485;
    *(uint8_t*)0x7fff001fef09 = t486;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t487;
    *(uint8_t*)0x7fff001fef36 = t488;
    *(uint8_t*)0x7fff001fef35 = t489;
    *(uint8_t*)0x7fff001fef34 = t490;
    *(uint8_t*)0x7fff001fef33 = t491;
    *(uint8_t*)0x7fff001fef32 = t492;
    *(uint8_t*)0x7fff001fef31 = t493;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t494;
    *(uint8_t*)0x7fff001fef66 = t495;
    *(uint8_t*)0x7fff001fef65 = t496;
    *(uint8_t*)0x7fff001fef64 = t497;
    *(uint8_t*)0x7fff001fef63 = t498;
    *(uint8_t*)0x7fff001fef62 = t499;
    *(uint8_t*)0x7fff001fef61 = t500;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t501;
    *(uint8_t*)0x7fff001fef7e = t502;
    *(uint8_t*)0x7fff001fef7d = t503;
    *(uint8_t*)0x7fff001fef7c = t504;
    *(uint8_t*)0x7fff001fef7b = t505;
    *(uint8_t*)0x7fff001fef7a = t506;
    *(uint8_t*)0x7fff001fef79 = t507;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t508;
    *(uint8_t*)0x7fff001fefbe = t509;
    *(uint8_t*)0x7fff001fefbd = t510;
    *(uint8_t*)0x7fff001fefbc = t511;
    *(uint8_t*)0x7fff001fefbb = t512;
    *(uint8_t*)0x7fff001fefba = t513;
    *(uint8_t*)0x7fff001fefb9 = t514;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803be772: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e1fa0c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e1fa1d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ae1b1d: push rbp
    *(uint8_t*)0x7fff001fee37 = t508;
    *(uint8_t*)0x7fff001fee36 = t509;
    *(uint8_t*)0x7fff001fee35 = t510;
    *(uint8_t*)0x7fff001fee34 = t511;
    *(uint8_t*)0x7fff001fee33 = t512;
    *(uint8_t*)0x7fff001fee32 = t513;
    *(uint8_t*)0x7fff001fee31 = t514;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ae1b2c: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x180ae1b38: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t515;
    *(uint8_t*)0x7fff001fed96 = t516;
    *(uint8_t*)0x7fff001fed95 = t517;
    *(uint8_t*)0x7fff001fed94 = t518;
    *(uint8_t*)0x7fff001fed93 = t519;
    *(uint8_t*)0x7fff001fed92 = t520;
    *(uint8_t*)0x7fff001fed91 = t521;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x180ae1b44: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t522;
    *(uint8_t*)0x7fff001fed0e = t523;
    *(uint8_t*)0x7fff001fed0d = t524;
    *(uint8_t*)0x7fff001fed0c = t525;
    *(uint8_t*)0x7fff001fed0b = t526;
    *(uint8_t*)0x7fff001fed0a = t527;
    *(uint8_t*)0x7fff001fed09 = t528;
    *(uint64_t*)0x7fff001fed08 = v2818;

    // 0x180ae1b79: cmp r9, rax
    *(bytes<0>*)<sym> = 0x326b7a728235b77a;

    // 0x180ae1bd2: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t529;
    *(uint8_t*)0x7fff001fecf6 = t530;
    *(uint8_t*)0x7fff001fecf5 = t531;
    *(uint8_t*)0x7fff001fecf4 = t532;
    *(uint8_t*)0x7fff001fecf3 = t533;
    *(uint8_t*)0x7fff001fecf2 = t534;
    *(uint8_t*)0x7fff001fecf1 = t535;
    *(uint64_t*)0x7fff001fecf0 = v2940;

    // 0x180ae1be1: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v2953;

    // 0x180ae1bf0: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t536;
    *(uint8_t*)0x7fff001fece6 = t537;
    *(uint8_t*)0x7fff001fece5 = t538;
    *(uint8_t*)0x7fff001fece4 = t539;
    *(uint8_t*)0x7fff001fece3 = t540;
    *(uint8_t*)0x7fff001fece2 = t541;
    *(uint8_t*)0x7fff001fece1 = t542;
    *(uint64_t*)0x7fff001fece0 = v2966;

    // 0x180ae1bff: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t543;
    *(uint8_t*)0x7fff001fecd6 = t544;
    *(uint8_t*)0x7fff001fecd5 = t545;
    *(uint8_t*)0x7fff001fecd4 = t546;
    *(uint8_t*)0x7fff001fecd3 = t547;
    *(uint8_t*)0x7fff001fecd2 = t548;
    *(uint8_t*)0x7fff001fecd1 = t549;
    *(uint64_t*)0x7fff001fecd0 = v2979;

    // 0x180ae1c0e: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v2992;

    // 0x180ae1c1d: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t550;
    *(uint8_t*)0x7fff001fecc6 = t551;
    *(uint8_t*)0x7fff001fecc5 = t552;
    *(uint8_t*)0x7fff001fecc4 = t553;
    *(uint8_t*)0x7fff001fecc3 = t554;
    *(uint8_t*)0x7fff001fecc2 = t555;
    *(uint8_t*)0x7fff001fecc1 = t556;
    *(uint64_t*)0x7fff001fecc0 = v3005;

    // 0x180ae1c2c: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t557;
    *(uint8_t*)0x7fff001fecbe = t558;
    *(uint8_t*)0x7fff001fecbd = t559;
    *(uint8_t*)0x7fff001fecbc = t560;
    *(uint8_t*)0x7fff001fecbb = t561;
    *(uint8_t*)0x7fff001fecba = t562;
    *(uint8_t*)0x7fff001fecb9 = t563;
    *(uint64_t*)0x7fff001fecb8 = v3018;

    // 0x180ae1c3b: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3031;

    // 0x180ae1c47: mov qword ptr [rbp - 0x188], rdx
    *(uint64_t*)0x7fff001feca8 = v3044;

    // 0x180ae1c56: mov qword ptr [rbp - 0x180], rdx
    *(uint64_t*)0x7fff001fecb0 = v3057;

    // 0x180ae1c65: mov qword ptr [rbp - 0x190], rdx
    *(uint64_t*)0x7fff001feca0 = v3070;

    // 0x180ae1c86: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fec88 = v2932;

    // 0x180ae1cd8: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fec88 = v3160;

    // 0x180ae1d2a: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fec88 = v3241;

    // 0x180ae1d7c: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fec88 = v3322;

    // 0x180ae1d93: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2881;

    // 0x180ae1db4: mov qword ptr [rbp - 0x130], rbx
    *(uint64_t*)0x7fff001fed00 = v3387;

    // 0x180ae1dc8: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v3407;

    // 0x180ae1dd2: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t564;
    *(uint8_t*)0x7fff001fecfe = t565;
    *(uint8_t*)0x7fff001fecfd = t566;
    *(uint8_t*)0x7fff001fecfc = t567;
    *(uint8_t*)0x7fff001fecfb = t568;
    *(uint8_t*)0x7fff001fecfa = t569;
    *(uint8_t*)0x7fff001fecf9 = t570;
    *(uint64_t*)0x7fff001fecf8 = v3426;

    // 0x180ae1ddc: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t571;
    *(uint8_t*)0x7fff001fecce = t572;
    *(uint8_t*)0x7fff001feccd = t573;
    *(uint8_t*)0x7fff001feccc = t574;
    *(uint8_t*)0x7fff001feccb = t575;
    *(uint8_t*)0x7fff001fecca = t576;
    *(uint8_t*)0x7fff001fecc9 = t577;
    *(uint64_t*)0x7fff001fecc8 = v3445;

    // 0x180ae1df3: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x8c4cdfddc20823f2;

    // 0x180ae1e27: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v3487;

    // 0x180ae1e3f: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3565;

    // 0x180ae1e66: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v2865;

    // 0x180ae1e81: mov qword ptr [rdx + rcx], rdi
    *(uint64_t*)0x7fff001fec88 = v3565;

    // 0x180ae1eb5: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfbf654b74c987a40;

    // 0x180ae1ebf: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3707;

    // 0x180ae1ec6: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x180ae1ecd: mov qword ptr [rbp - 0x198], r8
    *(uint64_t*)0x7fff001fec98 = v2831;

    // 0x180ae1f3f: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v3882;

    // 0x180ae1f98: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v2835;

    // 0x180ae1fa2: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3970;

    // 0x180ae1fb0: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3990;

    // 0x180ae1fd1: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4037;

    // 0x180ae1fe0: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x19283e;

    // 0x180ae1ffb: cmp dil, 0x1f
    *(bytes<0>*)<sym> = 0xe3;

    // 0x180ae2002: cmp dil, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x180ae2021: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x180ae2037: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v4169;

    // 0x180ae2047: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x104028;

    // 0x180ae204f: test eax, eax
    *(bytes<0>*)<sym> = 0x26d7c2;

    // 0x180ae2063: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v4180;

    // 0x180ae206e: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4301;

    // 0x180ae2074: cmp eax, r14d
    *(bytes<0>*)<sym> = 0xfff7dfec;

    // 0x180ae20a3: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4394;

    // 0x180ae20af: test r9d, r9d
    *(bytes<0>*)<sym> = 0x2fbfd7;

    // 0x180ae20c1: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xfffe534b;

    // 0x180ae20c9: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x1acb5;

    // 0x180ae2163: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4598;

    // 0x180ae218f: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v4713;

    // 0x180ae21b2: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4767;

    // 0x180ae21fd: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4856;

    // 0x180ae220e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4878;

    // 0x180ae223d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4950;

    // 0x180ae2280: cmp dword ptr [rbp - 0x40], ebx
    *(bytes<0>*)<sym> = 0xfff7dfec;

    // 0x180ae2288: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xffefbfd8;

    // 0x180ae22c6: cmp dword ptr [rbp - 0x98], r13d
    *(bytes<0>*)<sym> = 0xfffe534b;

    // 0x180ae22d7: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x1acb5;

    // 0x180ae22ea: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0xffffffc0;

    // 0x180ae22f6: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x3fffc0;

    // 0x180ae2356: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5385;

    // 0x180ae239f: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5477;

    // 0x180ae23f9: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae2400: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x309978;

    // 0x180ae243d: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae244c: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae2458: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x2eb5ad;

    // 0x180ae2472: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v5821;

    // 0x180ae24a9: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v5890;

    // 0x180ae252a: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v6032;

    // 0x180ae254e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb5c837670c264007;

    // 0x180ae2554: mov dword ptr [rbp - 0x78], ebx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180ae2592: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x489a9f7511e580bb;

    // 0x180ae2599: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v6172;

    // 0x180ae25e2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4843254fe19e0727;

    // 0x180ae2621: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v6340;

    // 0x180ae2731: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6651;

    // 0x180ae2806: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6900;

    // 0x180ae2856: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcedbaaa8ad6b9d7b;

    // 0x180ae286b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7016;

    // 0x180ae289b: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v7085;

    // 0x180ae28ab: mov qword ptr [rbp - 0x100], r14
    *(uint64_t*)0x7fff001fed30 = v6896;

    // 0x180ae28b5: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v6922;

    // 0x180ae292f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x25fb3d44c276593;

    // 0x180ae2971: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3b475713481dc02e;

    // 0x180ae29b5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9d77f299f832b709;

    // 0x180ae2a2c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7554;

    // 0x180ae2a57: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe6a0d097e38a1e8f;

    // 0x180ae2a60: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v7620;

    // 0x180ae2a9e: mov qword ptr [rcx + rdx], r15
    *(uint64_t*)0x7fff001fec88 = v7679;

    // 0x180ae2ab6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x962617bc29cfced9;

    // 0x180ae2af8: mov qword ptr [rcx + rdx], rax
    *(uint64_t*)0x7fff001fec88 = v7770;

    // 0x180ae2b1c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9f4bd081bb1efa2c;

    // 0x180ae2b5c: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v7896;

    // 0x180ae2b99: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7987;

    // 0x180ae2cc8: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v7976;

    // 0x180ae2d05: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v8384;

    // 0x180ae2d4e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8437;

    // 0x180ae2d6e: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8470;

    // 0x180ae2d94: mov qword ptr [rcx], r15
    *(uint64_t*)0x7fff001fee40 = v8429;

    // 0x180ae2d97: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t578;
    *(uint8_t*)0x7fff001fee4e = t579;
    *(uint8_t*)0x7fff001fee4d = t580;
    *(uint8_t*)0x7fff001fee4c = t581;
    *(uint8_t*)0x7fff001fee4b = t582;
    *(uint8_t*)0x7fff001fee4a = t583;
    *(uint8_t*)0x7fff001fee49 = t584;
    *(uint64_t*)0x7fff001fee48 = v8314;

    // 0x180ae2d9f: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v8539;

    // 0x180ae2dba: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v8492;

    // 0x180ae2e04: mov qword ptr [rcx + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t585;
    *(uint8_t*)0x7fff001fee7e = t586;
    *(uint8_t*)0x7fff001fee7d = t587;
    *(uint8_t*)0x7fff001fee7c = t588;
    *(uint8_t*)0x7fff001fee7b = t589;
    *(uint8_t*)0x7fff001fee7a = t590;
    *(uint8_t*)0x7fff001fee79 = t591;
    *(uint64_t*)0x7fff001fee78 = v8674;

    // 0x180ae2ea8: mov qword ptr [rcx + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t592;
    *(uint8_t*)0x7fff001feec6 = t593;
    *(uint8_t*)0x7fff001feec5 = t594;
    *(uint8_t*)0x7fff001feec4 = t595;
    *(uint8_t*)0x7fff001feec3 = t596;
    *(uint8_t*)0x7fff001feec2 = t597;
    *(uint8_t*)0x7fff001feec1 = t598;
    *(uint64_t*)0x7fff001feec0 = v8838;

    // 0x180ae2f12: mov qword ptr [rcx + 0x88], rbx
    *(uint64_t*)0x7fff001feec8 = v8934;

    // 0x180ae2f70: mov qword ptr [rcx + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = t599;
    *(uint8_t*)0x7fff001feee6 = t600;
    *(uint8_t*)0x7fff001feee5 = t601;
    *(uint8_t*)0x7fff001feee4 = t602;
    *(uint8_t*)0x7fff001feee3 = t603;
    *(uint8_t*)0x7fff001feee2 = t604;
    *(uint8_t*)0x7fff001feee1 = t605;
    *(uint64_t*)0x7fff001feee0 = v9024;

    // 0x180ae2fbc: mov qword ptr [rcx + 0xb8], r11
    *(uint8_t*)0x7fff001feeff = t606;
    *(uint8_t*)0x7fff001feefe = t607;
    *(uint8_t*)0x7fff001feefd = t608;
    *(uint8_t*)0x7fff001feefc = t609;
    *(uint8_t*)0x7fff001feefb = t610;
    *(uint8_t*)0x7fff001feefa = t611;
    *(uint8_t*)0x7fff001feef9 = t612;
    *(uint64_t*)0x7fff001feef8 = v9095;

    // 0x180ae2ff7: mov qword ptr [rcx + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t613;
    *(uint8_t*)0x7fff001fef0e = t614;
    *(uint8_t*)0x7fff001fef0d = t615;
    *(uint8_t*)0x7fff001fef0c = t616;
    *(uint8_t*)0x7fff001fef0b = t617;
    *(uint8_t*)0x7fff001fef0a = t618;
    *(uint8_t*)0x7fff001fef09 = t619;
    *(uint64_t*)0x7fff001fef08 = v9148;

    // 0x180ae3024: mov qword ptr [rcx + 0xf8], r10
    *(uint64_t*)0x7fff001fef38 = v9185;

    // 0x180ae307e: mov qword ptr [rcx + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t620;
    *(uint8_t*)0x7fff001fef66 = t621;
    *(uint8_t*)0x7fff001fef65 = t622;
    *(uint8_t*)0x7fff001fef64 = t623;
    *(uint8_t*)0x7fff001fef63 = t624;
    *(uint8_t*)0x7fff001fef62 = t625;
    *(uint8_t*)0x7fff001fef61 = t626;
    *(uint64_t*)0x7fff001fef60 = v9256;

    // 0x180ae3121: mov qword ptr [rax + 0x138], r10
    *(uint8_t*)0x7fff001fef7f = t627;
    *(uint8_t*)0x7fff001fef7e = t628;
    *(uint8_t*)0x7fff001fef7d = t629;
    *(uint8_t*)0x7fff001fef7c = t630;
    *(uint8_t*)0x7fff001fef7b = t631;
    *(uint8_t*)0x7fff001fef7a = t632;
    *(uint8_t*)0x7fff001fef79 = t633;
    *(uint64_t*)0x7fff001fef78 = v9450;

    // 0x180ae313f: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v9491;

    // 0x180ae3270: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v9828;

    // 0x180ae3286: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v9857;

    // 0x180ae328e: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v9849;

    // 0x180ae330f: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v9987;

    // 0x180ae3414: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10274;

    // 0x180ae343b: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10303;

    // 0x180ae345e: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0xdd;
    *(uint8_t*)0x7fff001fefee = 0x26;
    *(uint8_t*)0x7fff001fefed = 0x17;
    *(uint8_t*)0x7fff001fefec = 0xd6;
    *(uint8_t*)0x7fff001fefeb = 0x1a;
    *(uint8_t*)0x7fff001fefea = 0x34;
    *(uint8_t*)0x7fff001fefe9 = 0xa4;
    *(uint64_t*)0x7fff001fefe8 = v10330;

    // 0x180ae3477: mov qword ptr [r12 + 0x1b0], rsi
    *(uint8_t*)0x7fff001feff7 = 0x59;
    *(uint8_t*)0x7fff001feff6 = 0xb0;
    *(uint8_t*)0x7fff001feff5 = 0x5c;
    *(uint8_t*)0x7fff001feff4 = 0x6c;
    *(uint8_t*)0x7fff001feff3 = 0x83;
    *(uint8_t*)0x7fff001feff2 = 0xb9;
    *(uint8_t*)0x7fff001feff1 = 0x10;
    *(uint64_t*)0x7fff001feff0 = v10355;

    // 0x180eb1cb4: push rbp
    *(uint8_t*)0x7fff001fee37 = t634;
    *(uint8_t*)0x7fff001fee36 = t635;
    *(uint8_t*)0x7fff001fee35 = t636;
    *(uint8_t*)0x7fff001fee34 = t637;
    *(uint8_t*)0x7fff001fee33 = t638;
    *(uint8_t*)0x7fff001fee32 = t639;
    *(uint8_t*)0x7fff001fee31 = t640;
    *(uint64_t*)0x7fff001fee30 = v10598;

    // 0x180eb1ccf: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t641;
    *(uint8_t*)0x7fff001fed7e = t642;
    *(uint8_t*)0x7fff001fed7d = t643;
    *(uint8_t*)0x7fff001fed7c = t644;
    *(uint8_t*)0x7fff001fed7b = t645;
    *(uint8_t*)0x7fff001fed7a = t646;
    *(uint8_t*)0x7fff001fed79 = t647;
    *(uint64_t*)0x7fff001fed78 = v10627;

    // 0x180eb1cf9: cmp rcx, rax
    *(bytes<0>*)<sym> = t648;

    // 0x180eb1cfc: adc esi, 0
    *(bytes<0>*)<sym> = t649;

    // 0x180eb1d10: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfb0353bfe240caff;

    // 0x180eb1d23: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfb0353bfe240cb00;

    // 0x180eb1d29: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10731;

    // 0x180eb1d4f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x77c4219134600b2d;

    // 0x180eb1d52: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v10640;

    // 0x180eb1d66: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x77c4219134600b2e;

    // 0x180eb1d6d: mov dword ptr [rbp - 0x28], r10d
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x180eb1def: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t650;
    *(uint8_t*)0x7fff001fed8e = t651;
    *(uint8_t*)0x7fff001fed8d = t652;
    *(uint8_t*)0x7fff001fed8c = t653;
    *(uint8_t*)0x7fff001fed8b = t654;
    *(uint8_t*)0x7fff001fed8a = t655;
    *(uint8_t*)0x7fff001fed89 = t656;
    *(uint64_t*)0x7fff001fed88 = v10824;

    // 0x180eb1e18: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t657;
    *(uint8_t*)0x7fff001fedfe = t658;
    *(uint8_t*)0x7fff001fedfd = t659;
    *(uint8_t*)0x7fff001fedfc = t660;
    *(uint8_t*)0x7fff001fedfb = t661;
    *(uint8_t*)0x7fff001fedfa = t662;
    *(uint8_t*)0x7fff001fedf9 = t663;
    *(uint64_t*)0x7fff001fedf8 = v10933;

    // 0x180eb1e7c: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v11122;

    // 0x180eb1eb5: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v11179;

    // 0x180eb1ec9: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v11200;

    // 0x180eb1edc: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v11221;

    // 0x180eb1ee3: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v9826;

    // 0x180eb1eee: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v11247;

    // 0x180eb1efa: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t664;
    *(uint8_t*)0x7fff001fed76 = t665;
    *(uint8_t*)0x7fff001fed75 = t666;
    *(uint8_t*)0x7fff001fed74 = t667;
    *(uint8_t*)0x7fff001fed73 = t668;
    *(uint8_t*)0x7fff001fed72 = t669;
    *(uint8_t*)0x7fff001fed71 = t670;
    *(uint64_t*)0x7fff001fed70 = v11260;

    // 0x180eb1f06: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t671;
    *(uint8_t*)0x7fff001fed1e = t672;
    *(uint8_t*)0x7fff001fed1d = t673;
    *(uint8_t*)0x7fff001fed1c = t674;
    *(uint8_t*)0x7fff001fed1b = t675;
    *(uint8_t*)0x7fff001fed1a = t676;
    *(uint8_t*)0x7fff001fed19 = t677;
    *(uint64_t*)0x7fff001fed18 = v11273;

    // 0x180eb1f12: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v11286;

    // 0x180eb1f1e: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t678;
    *(uint8_t*)0x7fff001fed06 = t679;
    *(uint8_t*)0x7fff001fed05 = t680;
    *(uint8_t*)0x7fff001fed04 = t681;
    *(uint8_t*)0x7fff001fed03 = t682;
    *(uint8_t*)0x7fff001fed02 = t683;
    *(uint8_t*)0x7fff001fed01 = t684;
    *(uint64_t*)0x7fff001fed00 = v11299;

    // 0x180eb1f2d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t685;
    *(uint8_t*)0x7fff001fed16 = t686;
    *(uint8_t*)0x7fff001fed15 = t687;
    *(uint8_t*)0x7fff001fed14 = t688;
    *(uint8_t*)0x7fff001fed13 = t689;
    *(uint8_t*)0x7fff001fed12 = t690;
    *(uint8_t*)0x7fff001fed11 = t691;
    *(uint64_t*)0x7fff001fed10 = v11312;

    // 0x180eb1f3c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v11325;

    // 0x180eb1f48: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t692;
    *(uint8_t*)0x7fff001fedbe = t693;
    *(uint8_t*)0x7fff001fedbd = t694;
    *(uint8_t*)0x7fff001fedbc = t695;
    *(uint8_t*)0x7fff001fedbb = t696;
    *(uint8_t*)0x7fff001fedba = t697;
    *(uint8_t*)0x7fff001fedb9 = t698;
    *(uint64_t*)0x7fff001fedb8 = v11338;

    // 0x180eb1f54: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t699;
    *(uint8_t*)0x7fff001fedde = t700;
    *(uint8_t*)0x7fff001feddd = t701;
    *(uint8_t*)0x7fff001feddc = t702;
    *(uint8_t*)0x7fff001feddb = t703;
    *(uint8_t*)0x7fff001fedda = t704;
    *(uint8_t*)0x7fff001fedd9 = t705;
    *(uint64_t*)0x7fff001fedd8 = v11351;

    // 0x180eb1f68: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t706;
    *(uint8_t*)0x7fff001fedb6 = t707;
    *(uint8_t*)0x7fff001fedb5 = t708;
    *(uint8_t*)0x7fff001fedb4 = t709;
    *(uint8_t*)0x7fff001fedb3 = t710;
    *(uint8_t*)0x7fff001fedb2 = t711;
    *(uint8_t*)0x7fff001fedb1 = t712;
    *(uint64_t*)0x7fff001fedb0 = v11366;

    // 0x180eb1f7c: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v11381;

    // 0x180eb1f8b: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v11394;

    // 0x180eb1f9a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t713;
    *(uint8_t*)0x7fff001fede6 = t714;
    *(uint8_t*)0x7fff001fede5 = t715;
    *(uint8_t*)0x7fff001fede4 = t716;
    *(uint8_t*)0x7fff001fede3 = t717;
    *(uint8_t*)0x7fff001fede2 = t718;
    *(uint8_t*)0x7fff001fede1 = t719;
    *(uint64_t*)0x7fff001fede0 = v11407;

    // 0x180eb1fa6: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v11420;

    // 0x180eb1fb5: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v11433;

    // 0x180eb1fc4: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v11446;

    // 0x180eb1fd3: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v11459;

    // 0x180eb1fe2: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v11472;

    // 0x180eb2002: cmp rcx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eb2040: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eb206d: cmp r9, rcx
    *(bytes<0>*)<sym> = v11649;

    // 0x180eb208f: mov byte ptr [rcx + rax], r9b
    *(uint8_t*)0x18 = 0x0;

    // 0x180eb2097: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v11728;

    // 0x180eb20af: cmp rcx, rax
    *(bytes<0>*)<sym> = v11752;

    // 0x180eb20f4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7d3ec8ca0b6cd001;

    // 0x180eb2108: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7d3ec8ca0b6cd002;

    // 0x180eb2118: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v11878;

    // 0x180eb2129: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v11364;

    // 0x180eb2251: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t720;
    *(uint8_t*)0x7fff001fed2e = t721;
    *(uint8_t*)0x7fff001fed2d = t722;
    *(uint8_t*)0x7fff001fed2c = t723;
    *(uint8_t*)0x7fff001fed2b = t724;
    *(uint8_t*)0x7fff001fed2a = t725;
    *(uint8_t*)0x7fff001fed29 = t726;
    *(uint64_t*)0x7fff001fed28 = v12267;

    // 0x180eb226f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v12309;

    // 0x180eb22a7: mov qword ptr [rcx + rdx], r9
    *(uint8_t*)0x7fff001feccf = t727;
    *(uint8_t*)0x7fff001fecce = t728;
    *(uint8_t*)0x7fff001feccd = t729;
    *(uint8_t*)0x7fff001feccc = t730;
    *(uint8_t*)0x7fff001feccb = t731;
    *(uint8_t*)0x7fff001fecca = t732;
    *(uint8_t*)0x7fff001fecc9 = t733;
    *(uint64_t*)0x7fff001fecc8 = v12364;

    // 0x180eb22bf: cmp rsi, rax
    *(bytes<0>*)<sym> = t734;

    // 0x180eb22ca: and eax, r14d
    *(bytes<0>*)<sym> = t735;

    // 0x180eb22d0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t736;
    *(uint8_t*)0x7fff001fede6 = t737;
    *(uint8_t*)0x7fff001fede5 = t738;
    *(uint8_t*)0x7fff001fede4 = t739;
    *(uint8_t*)0x7fff001fede3 = t740;
    *(uint8_t*)0x7fff001fede2 = t741;
    *(uint8_t*)0x7fff001fede1 = t742;
    *(uint64_t*)0x7fff001fede0 = v12410;

    // 0x180eb23bb: mov qword ptr [rbp - 0x100], rbx
    *(uint64_t*)0x7fff001fed30 = v12440;

    // 0x180eb23f6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x36eadb73f9ae9978;

    // 0x180eb242b: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v12800;

    // 0x180eb2439: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v12829;

    // 0x180eb252b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v13101;

    // 0x180eb2536: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v13118;

    // 0x180eb2590: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v13211;

    // 0x180eb25d7: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v13295;

    // 0x180eb2628: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t743;
    *(uint8_t*)0x7fff001fed46 = t744;
    *(uint8_t*)0x7fff001fed45 = t745;
    *(uint8_t*)0x7fff001fed44 = t746;
    *(uint8_t*)0x7fff001fed43 = t747;
    *(uint8_t*)0x7fff001fed42 = t748;
    *(uint8_t*)0x7fff001fed41 = t749;
    *(uint64_t*)0x7fff001fed40 = v13392;

    // 0x180eb2652: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v13461;

    // 0x180eb2696: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t750;
    *(uint8_t*)0x7fff001fedfe = t751;
    *(uint8_t*)0x7fff001fedfd = t752;
    *(uint8_t*)0x7fff001fedfc = t753;
    *(uint8_t*)0x7fff001fedfb = t754;
    *(uint8_t*)0x7fff001fedfa = t755;
    *(uint8_t*)0x7fff001fedf9 = t756;
    *(uint64_t*)0x7fff001fedf8 = v13536;

    // 0x180eb26db: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v12629;

    // 0x180eb279f: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v13242;

    // 0x180eb2834: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v13978;

    // 0x180eb2934: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v14297;

    // 0x180eb2945: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v14317;

    // 0x180eb296c: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001fee47 = t757;
    *(uint8_t*)0x7fff001fee46 = t758;
    *(uint8_t*)0x7fff001fee45 = t759;
    *(uint8_t*)0x7fff001fee44 = t760;
    *(uint8_t*)0x7fff001fee43 = t761;
    *(uint8_t*)0x7fff001fee42 = t762;
    *(uint8_t*)0x7fff001fee41 = t763;
    *(uint64_t*)0x7fff001fee40 = v14356;

    // 0x180eb296f: mov qword ptr [rsi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t764;
    *(uint8_t*)0x7fff001fee4e = t765;
    *(uint8_t*)0x7fff001fee4d = t766;
    *(uint8_t*)0x7fff001fee4c = t767;
    *(uint8_t*)0x7fff001fee4b = t768;
    *(uint8_t*)0x7fff001fee4a = t769;
    *(uint8_t*)0x7fff001fee49 = t770;
    *(uint64_t*)0x7fff001fee48 = v13877;

    // 0x180eb2973: mov qword ptr [rsi + 0x38], rdi
    *(uint64_t*)0x7fff001fee78 = v14094;

    // 0x180eb2977: mov qword ptr [rsi + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t771;
    *(uint8_t*)0x7fff001feebe = t772;
    *(uint8_t*)0x7fff001feebd = t773;
    *(uint8_t*)0x7fff001feebc = t774;
    *(uint8_t*)0x7fff001feebb = t775;
    *(uint8_t*)0x7fff001feeba = t776;
    *(uint8_t*)0x7fff001feeb9 = t777;
    *(uint64_t*)0x7fff001feeb8 = v14143;

    // 0x180eb297b: mov qword ptr [rsi + 0x80], rax
    *(uint64_t*)0x7fff001feec0 = v14179;

    // 0x180eb2982: mov qword ptr [rsi + 0x88], r9
    *(uint64_t*)0x7fff001feec8 = v14199;

    // 0x180eb2989: mov qword ptr [rsi + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t778;
    *(uint8_t*)0x7fff001feee6 = t779;
    *(uint8_t*)0x7fff001feee5 = t780;
    *(uint8_t*)0x7fff001feee4 = t781;
    *(uint8_t*)0x7fff001feee3 = t782;
    *(uint8_t*)0x7fff001feee2 = t783;
    *(uint8_t*)0x7fff001feee1 = t784;
    *(uint64_t*)0x7fff001feee0 = v14221;

    // 0x180eb2990: mov qword ptr [rsi + 0xc8], rbx
    *(uint64_t*)0x7fff001fef08 = v14287;

    // 0x180eb29fe: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v14534;

    // 0x180eb2a06: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v14549;

    // 0x180eb2a2e: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v14602;

    // 0x180eb2a36: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v14620;

    // 0x180eb2a78: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v14677;

    // 0x180eb2b06: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t785;
    *(uint8_t*)0x7fff001fef66 = t786;
    *(uint8_t*)0x7fff001fef65 = t787;
    *(uint8_t*)0x7fff001fef64 = t788;
    *(uint8_t*)0x7fff001fef63 = t789;
    *(uint8_t*)0x7fff001fef62 = t790;
    *(uint8_t*)0x7fff001fef61 = t791;
    *(uint64_t*)0x7fff001fef60 = v14827;

    // 0x180eb2b2a: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t792;
    *(uint8_t*)0x7fff001fef7e = t793;
    *(uint8_t*)0x7fff001fef7d = t794;
    *(uint8_t*)0x7fff001fef7c = t795;
    *(uint8_t*)0x7fff001fef7b = t796;
    *(uint8_t*)0x7fff001fef7a = t797;
    *(uint8_t*)0x7fff001fef79 = t798;
    *(uint64_t*)0x7fff001fef78 = v14858;

    // 0x180eb2bd7: mov qword ptr [r12 + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v15063;

    // 0x180eb2c05: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v15105;

    // 0x180eb2c0d: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v15092;

    // 0x180eb2c35: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v15149;

    // 0x180eb2c87: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t799;
    *(uint8_t*)0x7fff001fefde = t800;
    *(uint8_t*)0x7fff001fefdd = t801;
    *(uint8_t*)0x7fff001fefdc = t802;
    *(uint8_t*)0x7fff001fefdb = t803;
    *(uint8_t*)0x7fff001fefda = t804;
    *(uint8_t*)0x7fff001fefd9 = t805;
    *(uint64_t*)0x7fff001fefd8 = v15254;

    // 0x1803ef281: call 0x18006a474
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xf2;
    *(uint64_t*)0x7fff001feff8 = 0x1803ef286;

    // 0x18006a47b: mov qword ptr [r9], rdx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v15481;

    // 0x18006a47e: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18006a484: mov qword ptr [rdx + 8], r9
    *(uint64_t*)0x8 = v15429;

    // 0x18006a48c: mov qword ptr [rax + 8], rdx
    *(uint64_t*)0x8 = v15514;

    // 0x18006a493: cmp r9, qword ptr [rcx + 8]
    *(bytes<0>*)<sym> = v15429;

    // 0x18006a4a4: mov qword ptr [rcx + 8], rax
    *(uint64_t*)0x8 = v15479;

    // 0x18006a4ae: mov qword ptr [rax + 0x10], r9
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v15429;

    // 0x18006a4b2: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v15479;

    // 0x1803ef28e: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xf2;
    *(uint64_t*)0x7fff001fee38 = 0x1803ef293;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t806;
    *(uint8_t*)0x7fff001fee4e = t807;
    *(uint8_t*)0x7fff001fee4d = t808;
    *(uint8_t*)0x7fff001fee4c = t809;
    *(uint8_t*)0x7fff001fee4b = t810;
    *(uint8_t*)0x7fff001fee4a = t811;
    *(uint8_t*)0x7fff001fee49 = t812;
    *(uint64_t*)0x7fff001fee48 = v15401;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v15479;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v15623;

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
    *(uint64_t*)0x7fff001fee78 = v15407;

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
    *(uint64_t*)0x7fff001fee28 = v15637;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t813;
    *(uint8_t*)0x7fff001fee26 = t814;
    *(uint8_t*)0x7fff001fee25 = t815;
    *(uint8_t*)0x7fff001fee24 = t816;
    *(uint8_t*)0x7fff001fee23 = t817;
    *(uint8_t*)0x7fff001fee22 = t818;
    *(uint8_t*)0x7fff001fee21 = t819;
    *(uint64_t*)0x7fff001fee20 = v15435;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v15748;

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
    *(uint64_t*)0x7fff001feeb8 = v15527;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v15514;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v15419;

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
    *(uint8_t*)0x7fff001feee7 = t820;
    *(uint8_t*)0x7fff001feee6 = t821;
    *(uint8_t*)0x7fff001feee5 = t822;
    *(uint8_t*)0x7fff001feee4 = t823;
    *(uint8_t*)0x7fff001feee3 = t824;
    *(uint8_t*)0x7fff001feee2 = t825;
    *(uint8_t*)0x7fff001feee1 = t826;
    *(uint64_t*)0x7fff001feee0 = v15423;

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
    *(uint8_t*)0x7fff001feeff = t827;
    *(uint8_t*)0x7fff001feefe = t828;
    *(uint8_t*)0x7fff001feefd = t829;
    *(uint8_t*)0x7fff001feefc = t830;
    *(uint8_t*)0x7fff001feefb = t831;
    *(uint8_t*)0x7fff001feefa = t832;
    *(uint8_t*)0x7fff001feef9 = t833;
    *(uint64_t*)0x7fff001feef8 = v15427;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v15764;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v15912;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v15429;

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
    *(uint8_t*)0x7fff001fef37 = t834;
    *(uint8_t*)0x7fff001fef36 = t835;
    *(uint8_t*)0x7fff001fef35 = t836;
    *(uint8_t*)0x7fff001fef34 = t837;
    *(uint8_t*)0x7fff001fef33 = t838;
    *(uint8_t*)0x7fff001fef32 = t839;
    *(uint8_t*)0x7fff001fef31 = t840;
    *(uint64_t*)0x7fff001fef30 = v15761;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v15437;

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
    *(uint8_t*)0x7fff001fef67 = t841;
    *(uint8_t*)0x7fff001fef66 = t842;
    *(uint8_t*)0x7fff001fef65 = t843;
    *(uint8_t*)0x7fff001fef64 = t844;
    *(uint8_t*)0x7fff001fef63 = t845;
    *(uint8_t*)0x7fff001fef62 = t846;
    *(uint8_t*)0x7fff001fef61 = t847;
    *(uint64_t*)0x7fff001fef60 = v15443;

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
    *(uint8_t*)0x7fff001fef7f = t848;
    *(uint8_t*)0x7fff001fef7e = t849;
    *(uint8_t*)0x7fff001fef7d = t850;
    *(uint8_t*)0x7fff001fef7c = t851;
    *(uint8_t*)0x7fff001fef7b = t852;
    *(uint8_t*)0x7fff001fef7a = t853;
    *(uint8_t*)0x7fff001fef79 = t854;
    *(uint64_t*)0x7fff001fef78 = v15447;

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
    *(uint64_t*)0x7fff001fefb0 = v15925;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t855;
    *(uint8_t*)0x7fff001fefbe = t856;
    *(uint8_t*)0x7fff001fefbd = t857;
    *(uint8_t*)0x7fff001fefbc = t858;
    *(uint8_t*)0x7fff001fefbb = t859;
    *(uint8_t*)0x7fff001fefba = t860;
    *(uint8_t*)0x7fff001fefb9 = t861;
    *(uint64_t*)0x7fff001fefb8 = v15457;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v15461;

    // 0x1803ef29d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v16191;

    // 0x18177b761: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v16224;

    // 0x18177b772: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v16245;

    // 0x180726525: push rbp
    *(uint8_t*)0x7fff001fee37 = t855;
    *(uint8_t*)0x7fff001fee36 = t856;
    *(uint8_t*)0x7fff001fee35 = t857;
    *(uint8_t*)0x7fff001fee34 = t858;
    *(uint8_t*)0x7fff001fee33 = t859;
    *(uint8_t*)0x7fff001fee32 = t860;
    *(uint8_t*)0x7fff001fee31 = t861;
    *(uint64_t*)0x7fff001fee30 = v15457;

    // 0x18072655d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6a7b7d9832143dd6;

    // 0x180726570: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9ac69605abb64614;

    // 0x180726584: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9ac69605abb64613;

    // 0x180726597: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v16389;

    // 0x1807265b0: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v16404;

    // 0x1807265ba: cmp r9d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807265d6: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807265fb: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v16536;

    // 0x180726634: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t862;
    *(uint8_t*)0x7fff001fedb6 = t863;
    *(uint8_t*)0x7fff001fedb5 = t864;
    *(uint8_t*)0x7fff001fedb4 = t865;
    *(uint8_t*)0x7fff001fedb3 = t866;
    *(uint8_t*)0x7fff001fedb2 = t867;
    *(uint8_t*)0x7fff001fedb1 = t868;
    *(uint64_t*)0x7fff001fedb0 = v16609;

    // 0x180726662: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t869;
    *(uint8_t*)0x7fff001fedfe = t870;
    *(uint8_t*)0x7fff001fedfd = t871;
    *(uint8_t*)0x7fff001fedfc = t872;
    *(uint8_t*)0x7fff001fedfb = t873;
    *(uint8_t*)0x7fff001fedfa = t874;
    *(uint8_t*)0x7fff001fedf9 = t875;
    *(uint64_t*)0x7fff001fedf8 = v16669;

    // 0x180726670: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v16698;

    // 0x18072667b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t876;
    *(uint8_t*)0x7fff001fedbe = t877;
    *(uint8_t*)0x7fff001fedbd = t878;
    *(uint8_t*)0x7fff001fedbc = t879;
    *(uint8_t*)0x7fff001fedbb = t880;
    *(uint8_t*)0x7fff001fedba = t881;
    *(uint8_t*)0x7fff001fedb9 = t882;
    *(uint64_t*)0x7fff001fedb8 = v16715;

    // 0x18072668c: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x2b;
    *(uint8_t*)0x7fff001fec2e = 0xed;
    *(uint8_t*)0x7fff001fec2d = 0xaa;
    *(uint8_t*)0x7fff001fec2c = 0x43;
    *(uint8_t*)0x7fff001fec2b = 0xd7;
    *(uint8_t*)0x7fff001fec2a = 0xf7;
    *(uint8_t*)0x7fff001fec29 = 0xd2;
    *(uint64_t*)0x7fff001fec28 = v16732;

    // 0x1807266a2: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v16759;

    // 0x1807266ad: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v16778;

    // 0x1807266ec: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t883;
    *(uint8_t*)0x7fff001fedae = t884;
    *(uint8_t*)0x7fff001fedad = t885;
    *(uint8_t*)0x7fff001fedac = t886;
    *(uint8_t*)0x7fff001fedab = t887;
    *(uint8_t*)0x7fff001fedaa = t888;
    *(uint8_t*)0x7fff001feda9 = t889;
    *(uint64_t*)0x7fff001feda8 = v16850;

    // 0x18072671a: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t890;
    *(uint8_t*)0x7fff001fed96 = t891;
    *(uint8_t*)0x7fff001fed95 = t892;
    *(uint8_t*)0x7fff001fed94 = t893;
    *(uint8_t*)0x7fff001fed93 = t894;
    *(uint8_t*)0x7fff001fed92 = t895;
    *(uint8_t*)0x7fff001fed91 = t896;
    *(uint64_t*)0x7fff001fed90 = v16565;

    // 0x180726724: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t897;
    *(uint8_t*)0x7fff001feca6 = t898;
    *(uint8_t*)0x7fff001feca5 = t899;
    *(uint8_t*)0x7fff001feca4 = t900;
    *(uint8_t*)0x7fff001feca3 = t901;
    *(uint8_t*)0x7fff001feca2 = t902;
    *(uint8_t*)0x7fff001feca1 = t903;
    *(uint64_t*)0x7fff001feca0 = v16921;

    // 0x180726755: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = t904;
    *(uint8_t*)0x7fff001fec86 = t905;
    *(uint8_t*)0x7fff001fec85 = t906;
    *(uint8_t*)0x7fff001fec84 = t907;
    *(uint8_t*)0x7fff001fec83 = t908;
    *(uint8_t*)0x7fff001fec82 = t909;
    *(uint8_t*)0x7fff001fec81 = t910;
    *(uint64_t*)0x7fff001fec80 = v16981;

    // 0x180726783: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = t911;
    *(uint8_t*)0x7fff001fec9e = t912;
    *(uint8_t*)0x7fff001fec9d = t913;
    *(uint8_t*)0x7fff001fec9c = t914;
    *(uint8_t*)0x7fff001fec9b = t915;
    *(uint8_t*)0x7fff001fec9a = t916;
    *(uint8_t*)0x7fff001fec99 = t917;
    *(uint64_t*)0x7fff001fec98 = v17039;

    // 0x1807267ae: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = t918;
    *(uint8_t*)0x7fff001fec4e = t919;
    *(uint8_t*)0x7fff001fec4d = t920;
    *(uint8_t*)0x7fff001fec4c = t921;
    *(uint8_t*)0x7fff001fec4b = t922;
    *(uint8_t*)0x7fff001fec4a = t923;
    *(uint8_t*)0x7fff001fec49 = t924;
    *(uint64_t*)0x7fff001fec48 = v16806;

    // 0x1807267bb: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t925;
    *(uint8_t*)0x7fff001fec96 = t926;
    *(uint8_t*)0x7fff001fec95 = t927;
    *(uint8_t*)0x7fff001fec94 = t928;
    *(uint8_t*)0x7fff001fec93 = t929;
    *(uint8_t*)0x7fff001fec92 = t930;
    *(uint8_t*)0x7fff001fec91 = t931;
    *(uint64_t*)0x7fff001fec90 = v17110;

    // 0x1807267ce: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf975aff7f32ad509;

    // 0x1807267d4: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v17146;

    // 0x1807267e7: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf975aff7f32ad50a;

    // 0x1807267f0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v17176;

    // 0x1807267f7: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v16187;

    // 0x180726854: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v16362;

    // 0x18072690e: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v17497;

    // 0x180726918: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v16341;

    // 0x180726923: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v17535;

    // 0x180726931: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v17552;

    // 0x18072695d: mov qword ptr [rbp - 0x1e0], rcx
    *(uint64_t*)0x7fff001fec50 = v17593;

    // 0x180726976: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v17612;

    // 0x180726984: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t932;
    *(uint8_t*)0x7fff001fedce = t933;
    *(uint8_t*)0x7fff001fedcd = t934;
    *(uint8_t*)0x7fff001fedcc = t935;
    *(uint8_t*)0x7fff001fedcb = t936;
    *(uint8_t*)0x7fff001fedca = t937;
    *(uint8_t*)0x7fff001fedc9 = t938;
    *(uint64_t*)0x7fff001fedc8 = v17627;

    // 0x180726992: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t939;
    *(uint8_t*)0x7fff001fec5e = t940;
    *(uint8_t*)0x7fff001fec5d = t941;
    *(uint8_t*)0x7fff001fec5c = t942;
    *(uint8_t*)0x7fff001fec5b = t943;
    *(uint8_t*)0x7fff001fec5a = t944;
    *(uint8_t*)0x7fff001fec59 = t945;
    *(uint64_t*)0x7fff001fec58 = v17652;

    // 0x18072699f: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t946;
    *(uint8_t*)0x7fff001fec3e = t947;
    *(uint8_t*)0x7fff001fec3d = t948;
    *(uint8_t*)0x7fff001fec3c = t949;
    *(uint8_t*)0x7fff001fec3b = t950;
    *(uint8_t*)0x7fff001fec3a = t951;
    *(uint8_t*)0x7fff001fec39 = t952;
    *(uint64_t*)0x7fff001fec38 = v17673;

    // 0x1807269c8: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v17724;

    // 0x180726a11: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v17811;

    // 0x180726a5b: cmp r11, rcx
    *(bytes<0>*)<sym> = t953;

    // 0x180726a62: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v17920;

    // 0x180726a94: and esi, edi
    *(bytes<0>*)<sym> = t954;

    // 0x180726a96: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = t955;
    *(uint8_t*)0x7fff001fec66 = t956;
    *(uint8_t*)0x7fff001fec65 = t957;
    *(uint8_t*)0x7fff001fec64 = t958;
    *(uint8_t*)0x7fff001fec63 = t959;
    *(uint8_t*)0x7fff001fec62 = t960;
    *(uint8_t*)0x7fff001fec61 = t961;
    *(uint64_t*)0x7fff001fec60 = v17978;

    // 0x180726b35: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v18162;

    // 0x180726b92: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa2745cf4b798e666;

    // 0x180726bc8: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v18331;

    // 0x180726bd9: mov qword ptr [rbp - 0x1c8], r10
    *(uint64_t*)0x7fff001fec68 = v18360;

    // 0x180726c8d: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v18569;

    // 0x180726ca8: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xda;
    *(uint8_t*)0x7fff001fede6 = 0xe6;
    *(uint8_t*)0x7fff001fede5 = 0x47;
    *(uint8_t*)0x7fff001fede4 = 0xa7;
    *(uint64_t*)0x7fff001fede0 = v18609;

    // 0x180726cb5: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0xd;
    *(uint8_t*)0x7fff001fed8e = 0xf2;
    *(uint8_t*)0x7fff001fed8d = 0x40;
    *(uint8_t*)0x7fff001fed8c = 0xc1;
    *(uint8_t*)0x7fff001fed8b = 0x7c;
    *(uint8_t*)0x7fff001fed8a = 0xea;
    *(uint8_t*)0x7fff001fed89 = 0xb1;
    *(uint64_t*)0x7fff001fed88 = v16322;

    // 0x180726ccf: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v18661;

    // 0x180726d22: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v18756;

    // 0x180726d36: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v18780;

    // 0x180726d6c: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x89;
    *(uint8_t*)0x7fff001fecb6 = 0x98;
    *(uint8_t*)0x7fff001fecb5 = 0x8d;
    *(uint8_t*)0x7fff001fecb4 = 0x1d;
    *(uint8_t*)0x7fff001fecb3 = 0xd6;
    *(uint8_t*)0x7fff001fecb2 = 0x9c;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v18849;

    // 0x180726e08: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v19032;

    // 0x180726e1d: cmp r11, rcx
    *(bytes<0>*)<sym> = t962;

    // 0x180726e20: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t963;
    *(uint8_t*)0x7fff001fee2f = t963;

    // 0x180726e53: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x22;
    *(uint8_t*)0x7fff001fed5e = 0xd5;
    *(uint8_t*)0x7fff001fed5d = 0x8f;
    *(uint8_t*)0x7fff001fed5c = 0xc6;
    *(uint8_t*)0x7fff001fed5b = 0xd9;
    *(uint8_t*)0x7fff001fed5a = 0xa5;
    *(uint8_t*)0x7fff001fed59 = 0xd7;
    *(uint64_t*)0x7fff001fed58 = v19112;

    // 0x180726e5e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v19125;

    // 0x180726e66: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v19138;

    // 0x180726e71: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v19151;

    // 0x180726e7f: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v19164;

    // 0x180726e8d: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v19177;

    // 0x180726e9b: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v19190;

    // 0x180726ea9: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v19203;

    // 0x180726eb7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t964;
    *(uint8_t*)0x7fff001fecee = t965;
    *(uint8_t*)0x7fff001feced = t966;
    *(uint8_t*)0x7fff001fecec = t967;
    *(uint8_t*)0x7fff001feceb = t968;
    *(uint8_t*)0x7fff001fecea = t969;
    *(uint8_t*)0x7fff001fece9 = t970;
    *(uint64_t*)0x7fff001fece8 = v19216;

    // 0x180726ec5: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v19229;

    // 0x180726ed3: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v19242;

    // 0x180726ee1: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v19255;

    // 0x180726ef0: mov qword ptr [rcx + r10], r10
    *(uint64_t*)0x7fff001fed20 = v19268;

    // 0x180726efc: mov qword ptr [rsi + rcx], r10
    *(uint64_t*)0x7fff001fed20 = v19268;

    // 0x180726f17: cmp r12, rcx
    *(bytes<0>*)<sym> = t971;

    // 0x180726f51: mov qword ptr [rcx + r9], rsi
    *(uint64_t*)0x7fff001fed20 = v19298;

    // 0x180726f69: cmp r15, rcx
    *(bytes<0>*)<sym> = t972;

    // 0x180726f7e: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t973;
    *(uint8_t*)0x7fff001fed0e = t974;
    *(uint8_t*)0x7fff001fed0d = t975;
    *(uint8_t*)0x7fff001fed0c = t976;
    *(uint8_t*)0x7fff001fed0b = t977;
    *(uint8_t*)0x7fff001fed0a = t978;
    *(uint8_t*)0x7fff001fed09 = t979;
    *(uint64_t*)0x7fff001fed08 = v18897;

    // 0x180726fae: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7fff001fed27 = t973;
    *(uint8_t*)0x7fff001fed26 = t974;
    *(uint8_t*)0x7fff001fed25 = t975;
    *(uint8_t*)0x7fff001fed24 = t976;
    *(uint8_t*)0x7fff001fed23 = t977;
    *(uint8_t*)0x7fff001fed22 = t978;
    *(uint8_t*)0x7fff001fed21 = t979;
    *(uint64_t*)0x7fff001fed20 = v18897;

    // 0x180726fbc: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t980;
    *(uint8_t*)0x7fff001fedb6 = t981;
    *(uint8_t*)0x7fff001fedb5 = t982;
    *(uint8_t*)0x7fff001fedb4 = t983;
    *(uint8_t*)0x7fff001fedb3 = t984;
    *(uint8_t*)0x7fff001fedb2 = t985;
    *(uint8_t*)0x7fff001fedb1 = t986;
    *(uint64_t*)0x7fff001fedb0 = v19498;

    // 0x180726ffc: movzx eax, al
    *(bytes<0>*)<sym> = t987;
    *(bytes<0>*)<sym> = t988;

    // 0x18072700c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v19606;

    // 0x180727013: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t989;
    *(uint8_t*)0x7fff001fedfe = t990;
    *(uint8_t*)0x7fff001fedfd = t991;
    *(uint8_t*)0x7fff001fedfc = t992;
    *(uint8_t*)0x7fff001fedfb = t993;
    *(uint8_t*)0x7fff001fedfa = t994;
    *(uint8_t*)0x7fff001fedf9 = t995;
    *(uint64_t*)0x7fff001fedf8 = v19630;

    // 0x180727054: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v19700;

    // 0x18072707f: movups xmmword ptr [rsi + r8], xmm0
    *(uint128_t*)0x7fff001fed20 = 0xffffffffffffffff85d191438e3801a8;

    // 0x18072709c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v19792;

    // 0x1807270c2: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t996;
    *(uint8_t*)0x7fff001fedd6 = t997;
    *(uint8_t*)0x7fff001fedd5 = t998;
    *(uint8_t*)0x7fff001fedd4 = t999;
    *(uint8_t*)0x7fff001fedd3 = t1000;
    *(uint8_t*)0x7fff001fedd2 = t1001;
    *(uint8_t*)0x7fff001fedd1 = t1002;
    *(uint64_t*)0x7fff001fedd0 = v19843;

    // 0x18072711a: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v19941;

    // 0x180727122: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v19959;

    // 0x180727151: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x180727160: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180727167: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072717e: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v20090;

    // 0x18072718d: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x18072719e: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1807271ac: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1807271b1: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1807271c0: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807271cb: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v20221;

    // 0x1807271da: mov dword ptr [rbp - 0xb4], r8d
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x1807271e6: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807271ed: mov dword ptr [rbp - 0x50], r8d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180727209: mov qword ptr [r10 + r15], r11
    *(uint64_t*)0x7fff001fed20 = v20293;

    // 0x180727223: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v20345;

    // 0x18072723a: cmp dword ptr [rbp - 0xbc], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072724a: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180727264: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072726d: test dword ptr [rbp - 0x120], 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180727283: cmp dword ptr [rbp - 0x48], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807272b0: mov qword ptr [r8 + r13], rcx
    *(uint64_t*)0x7fff001fed20 = v20504;

    // 0x1807272c1: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807272d3: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180727302: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180727397: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x1c7fe58;

    // 0x1807273a0: test r11d, r11d
    *(bytes<0>*)<sym> = 0x1c7fe58;

    // 0x1807273d6: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x1375e38;

    // 0x1807273ee: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v20979;

    // 0x1807273f5: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = 0xc8a1c8;

    // 0x18072740c: test r8d, r8d
    *(bytes<0>*)<sym> = 0x1375e38;

    // 0x18072759c: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x1807275a5: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0xf1c7f001;

    // 0x1807275bd: mov qword ptr [r11 + r14], r15
    *(uint8_t*)0x7fff001fed27 = t1003;
    *(uint8_t*)0x7fff001fed26 = t1004;
    *(uint8_t*)0x7fff001fed25 = t1005;
    *(uint8_t*)0x7fff001fed24 = t1006;
    *(uint8_t*)0x7fff001fed23 = t1007;
    *(uint8_t*)0x7fff001fed22 = t1008;
    *(uint8_t*)0x7fff001fed21 = t1009;
    *(uint64_t*)0x7fff001fed20 = v21523;

    // 0x1807275d7: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x1807275ee: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807275fc: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t1010;
    *(uint8_t*)0x7fff001fee46 = t1011;
    *(uint8_t*)0x7fff001fee45 = t1012;
    *(uint8_t*)0x7fff001fee44 = t1013;
    *(uint8_t*)0x7fff001fee43 = t1014;
    *(uint8_t*)0x7fff001fee42 = t1015;
    *(uint8_t*)0x7fff001fee41 = t1016;
    *(uint64_t*)0x7fff001fee40 = v21625;

    // 0x180727604: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t1017;
    *(uint8_t*)0x7fff001fee7e = t1018;
    *(uint8_t*)0x7fff001fee7d = t1019;
    *(uint8_t*)0x7fff001fee7c = t1020;
    *(uint8_t*)0x7fff001fee7b = t1021;
    *(uint8_t*)0x7fff001fee7a = t1022;
    *(uint8_t*)0x7fff001fee79 = t1023;
    *(uint64_t*)0x7fff001fee78 = v21638;

    // 0x180727609: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v20756;

    // 0x18072760e: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v21201;

    // 0x180727616: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v21221;

    // 0x18072761e: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v21479;

    // 0x180727626: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t1024;
    *(uint8_t*)0x7fff001fef36 = t1025;
    *(uint8_t*)0x7fff001fef35 = t1026;
    *(uint8_t*)0x7fff001fef34 = t1027;
    *(uint8_t*)0x7fff001fef33 = t1028;
    *(uint8_t*)0x7fff001fef32 = t1029;
    *(uint8_t*)0x7fff001fef31 = t1030;
    *(uint64_t*)0x7fff001fef30 = v21383;

    // 0x18072762e: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v21403;

    // 0x1807276ad: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v21857;

    // 0x1807276d1: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t1031;
    *(uint8_t*)0x7fff001fefbe = t1032;
    *(uint8_t*)0x7fff001fefbd = t1033;
    *(uint8_t*)0x7fff001fefbc = t1034;
    *(uint8_t*)0x7fff001fefbb = t1035;
    *(uint8_t*)0x7fff001fefba = t1036;
    *(uint8_t*)0x7fff001fefb9 = t1037;
    *(uint64_t*)0x7fff001fefb8 = v21888;

    // 0x180727717: movzx eax, al
    *(bytes<0>*)<sym> = t1038;
    *(bytes<0>*)<sym> = t1039;

    // 0x180727721: or eax, edi
    *(bytes<0>*)<sym> = t1040;

    // 0x180727745: mov qword ptr [r12 + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v22011;

    // 0x18072774d: mov qword ptr [r12 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v22003;

    // 0x180727771: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v22053;

    // 0x18072786f: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1041;
    *(uint8_t*)0x7fff001fefde = t1042;
    *(uint8_t*)0x7fff001fefdd = t1043;
    *(uint8_t*)0x7fff001fefdc = t1044;
    *(uint8_t*)0x7fff001fefdb = t1045;
    *(uint8_t*)0x7fff001fefda = t1046;
    *(uint8_t*)0x7fff001fefd9 = t1047;
    *(uint64_t*)0x7fff001fefd8 = v22305;

    // 0x180727884: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x40;
    *(uint8_t*)0x7fff001fefe1 = 0x36;
    *(uint64_t*)0x7fff001fefe0 = v22326;

    // 0x180f8617c: push rbp
    *(uint8_t*)0x7fff001fee37 = t1048;
    *(uint8_t*)0x7fff001fee36 = t1049;
    *(uint8_t*)0x7fff001fee35 = t1050;
    *(uint8_t*)0x7fff001fee34 = t1051;
    *(uint8_t*)0x7fff001fee33 = t1052;
    *(uint8_t*)0x7fff001fee32 = t1053;
    *(uint8_t*)0x7fff001fee31 = t1054;
    *(uint64_t*)0x7fff001fee30 = v22541;

    // 0x180f8618b: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = t1055;
    *(uint8_t*)0x7fff001feb86 = t1056;
    *(uint8_t*)0x7fff001feb85 = t1057;
    *(uint8_t*)0x7fff001feb84 = t1058;
    *(uint8_t*)0x7fff001feb83 = t1059;
    *(uint8_t*)0x7fff001feb82 = t1060;
    *(uint8_t*)0x7fff001feb81 = t1061;
    *(uint64_t*)0x7fff001feb80 = v22568;

    // 0x180f86197: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t1062;
    *(uint8_t*)0x7fff001fec5e = t1063;
    *(uint8_t*)0x7fff001fec5d = t1064;
    *(uint8_t*)0x7fff001fec5c = t1065;
    *(uint8_t*)0x7fff001fec5b = t1066;
    *(uint8_t*)0x7fff001fec5a = t1067;
    *(uint8_t*)0x7fff001fec59 = t1068;
    *(uint64_t*)0x7fff001fec58 = v22581;

    // 0x180f861a3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t1069;
    *(uint8_t*)0x7fff001fecfe = t1070;
    *(uint8_t*)0x7fff001fecfd = t1071;
    *(uint8_t*)0x7fff001fecfc = t1072;
    *(uint8_t*)0x7fff001fecfb = t1073;
    *(uint8_t*)0x7fff001fecfa = t1074;
    *(uint8_t*)0x7fff001fecf9 = t1075;
    *(uint64_t*)0x7fff001fecf8 = v22594;

    // 0x180f861af: mov qword ptr [rbp - 0x360], rax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x1;
    *(uint8_t*)0x7fff001fead3 = 0x7f;
    *(uint8_t*)0x7fff001fead2 = 0xff;
    *(uint8_t*)0x7fff001fead1 = 0xb6;
    *(uint64_t*)0x7fff001fead0 = v22607;

    // 0x180f861be: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t1076;
    *(uint8_t*)0x7fff001fecf6 = t1077;
    *(uint8_t*)0x7fff001fecf5 = t1078;
    *(uint8_t*)0x7fff001fecf4 = t1079;
    *(uint8_t*)0x7fff001fecf3 = t1080;
    *(uint8_t*)0x7fff001fecf2 = t1081;
    *(uint8_t*)0x7fff001fecf1 = t1082;
    *(uint64_t*)0x7fff001fecf0 = v22620;

    // 0x180f861e4: cmp r9, rcx
    *(bytes<0>*)<sym> = t1083;

    // 0x180f861fb: cmp r9, rcx
    *(bytes<0>*)<sym> = t1084;

    // 0x180f8622a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v22709;

    // 0x180f8623b: mov qword ptr [rbp - 0x358], r12
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x7f;
    *(uint8_t*)0x7fff001feadc = 0xff;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x1f;
    *(uint8_t*)0x7fff001fead9 = 0xee;
    *(uint64_t*)0x7fff001fead8 = v21623;

    // 0x180f8624a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v22753;

    // 0x180f86259: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t1085;
    *(uint8_t*)0x7fff001fed7e = t1086;
    *(uint8_t*)0x7fff001fed7d = t1087;
    *(uint8_t*)0x7fff001fed7c = t1088;
    *(uint8_t*)0x7fff001fed7b = t1089;
    *(uint8_t*)0x7fff001fed7a = t1090;
    *(uint8_t*)0x7fff001fed79 = t1091;
    *(uint64_t*)0x7fff001fed78 = v22766;

    // 0x180f86268: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t1092;
    *(uint8_t*)0x7fff001fedf6 = t1093;
    *(uint8_t*)0x7fff001fedf5 = t1094;
    *(uint8_t*)0x7fff001fedf4 = t1095;
    *(uint8_t*)0x7fff001fedf3 = t1096;
    *(uint8_t*)0x7fff001fedf2 = t1097;
    *(uint8_t*)0x7fff001fedf1 = t1098;
    *(uint64_t*)0x7fff001fedf0 = v22779;

    // 0x180f8627c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22794;

    // 0x180f86288: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x60;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x4;
    *(uint64_t*)0x7fff001fec50 = v22807;

    // 0x180f86297: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t1099;
    *(uint8_t*)0x7fff001fedfe = t1100;
    *(uint8_t*)0x7fff001fedfd = t1101;
    *(uint8_t*)0x7fff001fedfc = t1102;
    *(uint8_t*)0x7fff001fedfb = t1103;
    *(uint8_t*)0x7fff001fedfa = t1104;
    *(uint8_t*)0x7fff001fedf9 = t1105;
    *(uint64_t*)0x7fff001fedf8 = v22820;

    // 0x180f862a3: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t1106;
    *(uint8_t*)0x7fff001fecde = t1107;
    *(uint8_t*)0x7fff001fecdd = t1108;
    *(uint8_t*)0x7fff001fecdc = t1109;
    *(uint8_t*)0x7fff001fecdb = t1110;
    *(uint8_t*)0x7fff001fecda = t1111;
    *(uint8_t*)0x7fff001fecd9 = t1112;
    *(uint64_t*)0x7fff001fecd8 = v22833;

    // 0x180f862b2: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v22846;

    // 0x180f862c1: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v22859;

    // 0x180f862e0: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t1113;
    *(uint8_t*)0x7fff001fee26 = t1114;
    *(uint8_t*)0x7fff001fee25 = t1115;
    *(uint8_t*)0x7fff001fee24 = t1116;
    *(uint8_t*)0x7fff001fee23 = t1117;
    *(uint8_t*)0x7fff001fee22 = t1118;
    *(uint8_t*)0x7fff001fee21 = t1119;
    *(uint64_t*)0x7fff001fee20 = v22633;

    // 0x180f86300: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22675;

    // 0x180f8630b: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf0;
    *(uint64_t*)0x7fff001fecd0 = v22792;

    // 0x180f86323: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x85;
    *(uint8_t*)0x7fff001fed66 = 0xd1;
    *(uint8_t*)0x7fff001fed65 = 0x91;
    *(uint8_t*)0x7fff001fed64 = 0x43;
    *(uint8_t*)0x7fff001fed63 = 0x8e;
    *(uint8_t*)0x7fff001fed62 = 0x38;
    *(uint8_t*)0x7fff001fed61 = 0x1;
    *(uint64_t*)0x7fff001fed60 = v22982;

    // 0x180f86371: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x85;
    *(uint8_t*)0x7fff001fedce = 0xd1;
    *(uint8_t*)0x7fff001fedcd = 0x91;
    *(uint8_t*)0x7fff001fedcc = 0x43;
    *(uint8_t*)0x7fff001fedcb = 0x8e;
    *(uint8_t*)0x7fff001fedca = 0x38;
    *(uint8_t*)0x7fff001fedc9 = 0x1;
    *(uint64_t*)0x7fff001fedc8 = v22874;

    // 0x180f8637c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffe38e3801a8;

    // 0x180f86383: cmp rcx, 1
    *(bytes<0>*)<sym> = 0x1c71c7fe57;

    // 0x180f8640a: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v23136;

    // 0x180f86433: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x66;
    *(uint8_t*)0x7fff001fedc6 = 0x1e;
    *(uint8_t*)0x7fff001fedc5 = 0x19;
    *(uint8_t*)0x7fff001fedc4 = 0xc7;
    *(uint8_t*)0x7fff001fedc3 = 0x2c;
    *(uint8_t*)0x7fff001fedc2 = 0xf0;
    *(uint8_t*)0x7fff001fedc1 = 0xaa;
    *(uint64_t*)0x7fff001fedc0 = v23230;

    // 0x180f86449: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v23357;

    // 0x180f86483: mov qword ptr [rcx + rsi], r15
    *(uint8_t*)0x7fff001fed1f = 0x85;
    *(uint8_t*)0x7fff001fed1e = 0xd1;
    *(uint8_t*)0x7fff001fed1d = 0x91;
    *(uint8_t*)0x7fff001fed1c = 0x43;
    *(uint8_t*)0x7fff001fed1b = 0x8e;
    *(uint8_t*)0x7fff001fed1a = 0x38;
    *(uint8_t*)0x7fff001fed19 = 0x1;
    *(uint64_t*)0x7fff001fed18 = v22874;

    // 0x180f8649e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v23450;

    // 0x180f864c1: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xfd;
    *(uint64_t*)0x7fff001fecc8 = v22898;

    // 0x180f864e8: cmp rbx, rdi
    *(bytes<0>*)<sym> = t1120;

    // 0x180f864ef: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v23537;

    // 0x180f8650a: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t1121;
    *(uint8_t*)0x7fff001fed0e = t1122;
    *(uint8_t*)0x7fff001fed0d = t1123;
    *(uint8_t*)0x7fff001fed0c = t1124;
    *(uint8_t*)0x7fff001fed0b = t1125;
    *(uint8_t*)0x7fff001fed0a = t1126;
    *(uint8_t*)0x7fff001fed09 = t1127;
    *(uint64_t*)0x7fff001fed08 = v23556;

    // 0x180f8651f: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t1128;
    *(uint8_t*)0x7fff001fed06 = t1129;
    *(uint8_t*)0x7fff001fed05 = t1130;
    *(uint8_t*)0x7fff001fed04 = t1131;
    *(uint8_t*)0x7fff001fed03 = t1132;
    *(uint8_t*)0x7fff001fed02 = t1133;
    *(uint8_t*)0x7fff001fed01 = t1134;
    *(uint64_t*)0x7fff001fed00 = v23585;

    // 0x180f86526: cmp rdi, r10
    *(bytes<0>*)<sym> = t1135;

    // 0x180f86529: adc r8d, 0
    *(bytes<0>*)<sym> = t1136;

    // 0x180f86587: mov qword ptr [rbp - 0x238], r15
    *(uint8_t*)0x7fff001febff = 0xff;
    *(uint8_t*)0x7fff001febfe = 0xff;
    *(uint8_t*)0x7fff001febfd = 0xff;
    *(uint8_t*)0x7fff001febfc = 0xff;
    *(uint8_t*)0x7fff001febfb = 0xff;
    *(uint8_t*)0x7fff001febfa = 0xff;
    *(uint8_t*)0x7fff001febf9 = 0xfa;
    *(uint64_t*)0x7fff001febf8 = v23479;

    // 0x180f86592: mov qword ptr [rbp - 0x250], r9
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v23487;

    // 0x180f865d0: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v23709;

    // 0x180f865e7: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v23848;
```
