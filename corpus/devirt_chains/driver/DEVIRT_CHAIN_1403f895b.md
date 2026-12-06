# Devirtualized pseudocode — chain driver_1403f895b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f895b` |
| seed | `0x96b4ca8947cdfe62` |
| insns_emulated | `4000` |
| expected_insns | `2114` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25408` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1974 |
| raw mem_writes | 5708 |
| stmts after lifting | 4188 |
| constant-only writes before fold | 2122 |
| constant-only writes after fold  | 2122 |
| byte-stores coalesced | 219 |
| stmts killed by DCE | 1493 |
| CSE duplicate RHS avoided | 91 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.83 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2540a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4101)
    t2 = zext<?>(v4104)
    t3 = zext<?>(v4114)
    t4 = zext<?>(v4117)
    t5 = zext<?>(v4125)
    t6 = zext<?>(v4134)
    t7 = zext<?>(v4143)
    t8 = zext<?>(v4151)
    t9 = zext<?>(v4160)
   t10 = zext<?>(v4169)
   t11 = zext<?>(v4178)
   t12 = (v4186 >> 0x1a)
   t13 = zext<?>(v4195)
   t14 = zext<?>(v4198)
   t15 = (v4206 >> 0x19)
   t16 = zext<?>(v4217)
   t17 = concat(0x0, (((~(v4234) & ~(v4238)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v4250)
   t19 = zext<?>(v4261)
   t20 = zext<?>(v4270)
   t21 = (v4271 << 0x1a)
   t22 = (v4179 | v4281)
   t23 = zext<?>(v4295)
   t24 = zext<?>(v4303)
   t25 = (v4311 >> 0x34)
   t26 = (v4320 >> 0x33)
   t27 = zext<?>(v4331)
   t28 = zext<?>(v4339)
   t29 = zext<?>(v4347)
   t30 = concat(0x0, ((v4379 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v4383)
   t32 = concat(0x0, (((~(v4400) & ~(v4404)) == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v4408)
   t34 = zext<?>(v4416)
   t35 = concat(extract<63:16>(v4313), (extract<15:0>(v4313) + zext<?>(v4426)))
   t36 = zext<?>(v4440)
   t37 = (v4449 & v4288)
   t38 = zext<?>(v4458)
   t39 = (v4459 << 0x34)
   t40 = (v4451 | v4467)
   t41 = (v5368 ^ v5364)
   t42 = (v5370 * v5364)
   t43 = (v5381 >> 0x3c)
   t44 = (v5390 >> 0x20)
   t45 = (v5392 >> (zext<64>(extract<7:0>(v5383)) & 0x3f))
   t46 = (v5399 ^ v5377)
   t47 = (v5415 ^ v5413)
   t48 = (v5417 * v5413)
   t49 = (v5428 >> 0x3c)
   t50 = (v5437 >> 0x20)
   t51 = (v5439 >> (zext<64>(extract<7:0>(v5430)) & 0x3f))
   t52 = (v5406 * v5364)
   t53 = (v5446 ^ v5424)
   t54 = (v5457 * v5413)
   t55 = (v5464 ^ v5453)
   t56 = concat(0x0, ((v5573 == 1) ? 0x1 : 0x0))
   t57 = (v5591 ^ v5587)
   t58 = (v5593 * v5587)
   t59 = (v5604 >> 0x3c)
   t60 = (v5613 >> 0x20)
   t61 = (v5615 >> (zext<64>(extract<7:0>(v5606)) & 0x3f))
   t62 = (v5622 ^ v5600)
   t63 = (v5652 * v5587)
   t64 = (v5659 ^ v5453)
   t65 = concat(extract<63:8>(v4332), ((v5678 == 1) ? 0x1 : 0x0))
   t66 = (v5688 ^ v5686)
   t67 = (v5690 * v5686)
   t68 = (v5701 >> 0x3c)
   t69 = (v5710 >> 0x20)
   t70 = (v5712 >> (zext<64>(extract<7:0>(v5703)) & 0x3f))
   t71 = (v5719 ^ v5697)
   t72 = (v5743 * v5686)
   t73 = (v5750 ^ v5453)
   t74 = concat(extract<63:8>(v5728), ((v5769 == 1) ? 0x1 : 0x0))
   t75 = (v5779 ^ v5777)
   t76 = (v5781 * v5777)
   t77 = (v5792 >> 0x3c)
   t78 = (v5801 >> 0x20)
   t79 = (v5803 >> (zext<64>(extract<7:0>(v5794)) & 0x3f))
   t80 = (v5810 ^ v5788)
   t81 = (v5817 * v5777)
   t82 = (v5824 ^ v5453)
   t83 = (v5896 + v5848)
   t84 = concat(extract<63:8>(v4332), (((v5678 == 1) ? 0x1 : 0x0) & ((v5573 == 1) ? 0x1 : 0x0)))
   t85 = concat(extract<63:8>(v4332), ((((v5678 == 1) ? 0x1 : 0x0) & ((v5573 == 1) ? 0x1 : 0x0)) & ((v5769 == 1) ? 0x1 : 0x0)))
   t86 = zext<?>(v5950)
   t87 = concat(extract<63:8>(v4332), 0x0)
   t88 = zext<?>(v6422)
   t89 = concat(extract<63:8>(v6423), 0x0)
   t90 = (v6687 & 0xffffffffffffff00)
   t91 = (v6700 + v6708)
   t92 = (v6710 - v6748)
   t93 = (v6718 - v6766)
   t94 = (v6796 - v6782)
   t95 = (v6911 - v3339)
   t96 = (v6913 + v6921)
   t97 = (v6937 - v6933)
   t98 = (v6923 - v6933)
   t99 = (v6933 + v3448)
  t100 = -(v7014)
  t101 = (v7030 - v7014)
  t102 = (v7032 - v7026)
  t103 = (v7138 - v7136)
  t104 = (v7155 + v7136)
  t105 = (v7026 + v7014)
  t106 = (v7016 - v7026)
  t107 = (v7248 + v3078)
  t108 = (v7267 + v3448)
  t109 = concat(0x0, (((v5573 == 1) ? 0x1 : 0x0) & ((v5769 == 1) ? 0x1 : 0x0)))
  t110 = concat(0x0, ((((v5573 == 1) ? 0x1 : 0x0) & ((v5769 == 1) ? 0x1 : 0x0)) & ((v5678 == 1) ? 0x1 : 0x0)))
  t111 = zext<?>(v7375)
  t112 = zext<?>(v7408)
  t113 = (v7547 & v7549)
  t114 = (v7551 + v7551)
  t115 = (v7549 + v7566)
  t116 = (v7568 - v7558)
  t117 = (v7570 & v7580)
  t118 = (v7589 >> 0x2a)
  t119 = (v7549 >> 0x29)
  t120 = zext<?>(v7605)
  t121 = zext<?>(v7621)
  t122 = (v7572 & v7580)
  t123 = zext<?>(v7645)
  t124 = zext<?>(v7654)
  t125 = (v7655 << 0x2a)
  t126 = (v7663 | v7630)
  t127 = (v7677 - v7670)
  t128 = (v7693 - v7670)
  t129 = (v7670 + v7689)
  t130 = (v7695 - v7689)
  t131 = (v7679 - v7689)
  t132 = (v7800 + v7792)
  t133 = (v9101 - v9103)
  t134 = (v9105 - v9200)
  t135 = (v9215 + v9207)
  t136 = (v9200 + v9103)
  t137 = (v9229 + v9225)
  t138 = (v9326 & v9322)
  t139 = (v9335 >> 0x1b)
  t140 = (v9337 & v9322)
  t141 = (v9344 * 0x4ee469d)
  t142 = (v9366 << 0x1b)
  t143 = (v9328 * 0x1cb748f)
  t144 = (v9379 << 0x1b)
  t145 = (v9328 * 0x4ee469d)
  t146 = (v9381 + v9388)
  t147 = (v9392 + v9368)
  t148 = (v9400 & v9410)
  t149 = (v9410 & v9402)
  t150 = (v9426 & v9402)
  t151 = (v9428 + v9428)
  t152 = (v9402 + v9443)
  t153 = (v9445 - v9435)
  t154 = zext<?>(v9463)
  t155 = zext<?>(v9468)
  t156 = zext<?>(v9473)
  t157 = (v9362 >> 0x1b)
  t158 = zext<?>(v9489)
  t159 = (v9324 >> 0x36)
  t160 = zext<?>(v9505)
  t161 = (v9375 >> 0x1b)
  t162 = zext<?>(v9517)
  t163 = zext<?>(v9526)
  t164 = (v9453 & v9535)
  t165 = (v9544 >> 0x25)
  t166 = concat(0x0, (((~(v9562) & ~(v9566)) == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v9578)
  t168 = (v9419 >> 0x24)
  t169 = zext<?>(v9605)
  t170 = zext<?>(v9613)
  t171 = zext<?>(v9621)
  t172 = zext<?>(v9629)
  t173 = zext<?>(v9647)
  t174 = (v9455 & v9535)
  t175 = zext<?>(v9671)
  t176 = zext<?>(v9680)
  t177 = (v9681 << 0x25)
  t178 = (v9689 | v9656)
  t179 = (v9853 - v9727)
  t180 = (v10255 ^ v10251)
  t181 = (v10257 * v10251)
  t182 = (v10268 >> 0x3c)
  t183 = (v10277 >> 0x20)
  t184 = (v10279 >> (zext<64>(extract<7:0>(v10270)) & 0x3f))
  t185 = (v10286 ^ v10264)
  t186 = (v10316 * v10251)
  t187 = (v10329 ^ v10327)
  t188 = (v10333 * v10327)
  t189 = (v10344 >> 0x3c)
  t190 = (v10353 >> 0x20)
  t191 = (v10355 >> (zext<64>(extract<7:0>(v10346)) & 0x3f))
  t192 = (v10253 ^ v10369)
  t193 = (v10371 * v10369)
  t194 = (v10382 >> 0x3c)
  t195 = (v10391 >> 0x20)
  t196 = (v10393 >> (zext<64>(extract<7:0>(v10384)) & 0x3f))
  t197 = (v10362 ^ v10340)
  t198 = (v10407 * v10327)
  t199 = (v10400 ^ v10378)
  t200 = (v10418 * v10369)
  t201 = (v10425 ^ v10323)
  t202 = (v10436 ^ v10429)
  t203 = (v10447 ^ v10445)
  t204 = (v10449 * v10445)
  t205 = (v10460 >> 0x3c)
  t206 = (v10469 >> 0x20)
  t207 = (v10471 >> (zext<64>(extract<7:0>(v10462)) & 0x3f))
  t208 = (v10478 ^ v10456)
  t209 = (v10485 * v10445)
  t210 = (v10492 ^ v10323)
  t211 = (v10503 ^ v10496)
  t212 = (v10414 ^ v10323)
  t213 = (v10562 + v10544)
  t214 = (v10505 | v10438)
  t215 = concat(0x0, ((v10584 == 1) ? 0x1 : 0x0))
  t216 = (v10590 ^ v10588)
  t217 = (v10592 * v10588)
  t218 = (v10603 >> 0x3c)
  t219 = (v10612 >> 0x20)
  t220 = (v10614 >> (zext<64>(extract<7:0>(v10605)) & 0x3f))
  t221 = (v10621 ^ v10599)
  t222 = (v10628 * v10588)
  t223 = (v10635 ^ v10323)
  t224 = concat(0x0, ((v10661 == 1) ? 0x1 : 0x0))
  t225 = (v10671 ^ v10667)
  t226 = (v10673 * v10667)
  t227 = (v10684 >> 0x3c)
  t228 = (v10693 >> 0x20)
  t229 = (v10695 >> (zext<64>(extract<7:0>(v10686)) & 0x3f))
  t230 = zext<?>(v10709)
  t231 = (v10702 ^ v10680)
  t232 = (v10728 * v10667)
  t233 = (v10741 ^ v10739)
  t234 = (v10745 * v10739)
  t235 = (v10756 >> 0x3c)
  t236 = (v10765 >> 0x20)
  t237 = (v10767 >> (zext<64>(extract<7:0>(v10758)) & 0x3f))
  t238 = (v10774 ^ v10752)
  t239 = (v10781 * v10739)
  t240 = (v10735 ^ v10788)
  t241 = (v10799 ^ v10792)
  t242 = (v10669 ^ v10808)
  t243 = (v10810 * v10808)
  t244 = (v10821 >> 0x3c)
  t245 = (v10830 >> 0x20)
  t246 = (v10832 >> (zext<64>(extract<7:0>(v10823)) & 0x3f))
  t247 = (v10839 ^ v10817)
  t248 = (v10846 * v10808)
  t249 = (v10853 ^ v10788)
  t250 = (v10866 ^ v10864)
  t251 = (v10870 * v10864)
  t252 = (v10881 >> 0x3c)
  t253 = (v10890 >> 0x20)
  t254 = (v10892 >> (zext<64>(extract<7:0>(v10883)) & 0x3f))
  t255 = (v10906 ^ v10857)
  t256 = (v10908 | v10801)
  t257 = (v10899 ^ v10877)
  t258 = (v10922 * v10864)
  t259 = (v10929 ^ v10788)
  t260 = (v10940 ^ v10933)
  t261 = (v10564 * v10710)
  t262 = (v10975 - v10949)
  t263 = (v10942 | v10915)
  t264 = concat(0x0, ((v11001 == 1) ? 0x1 : 0x0))
  t265 = (v11009 ^ v11007)
  t266 = (v11011 * v11007)
  t267 = (v11022 >> 0x3c)
  t268 = (v11031 >> 0x20)
  t269 = (v11033 >> (zext<64>(extract<7:0>(v11024)) & 0x3f))
  t270 = zext<?>(v11047)
  t271 = (v11040 ^ v11018)
  t272 = (v11066 * v11007)
  t273 = (v11073 ^ v10788)
  t274 = (v10985 + v10949)
  t275 = (v11103 - v11095)
  t276 = (v11113 + v11105)
  t277 = (v11115 * v11048)
  t278 = (v11123 + v11095)
  t279 = (v11431 - v11127)
  t280 = (v11532 - v11127)
  t281 = (v11539 - v11454)
  t282 = (v11555 + v11547)
  t283 = (v11569 ^ v11565)
  t284 = (v11571 * v11565)
  t285 = (v11582 >> 0x3c)
  t286 = (v11591 >> 0x20)
  t287 = (v11593 >> (zext<64>(extract<7:0>(v11584)) & 0x3f))
  t288 = (v11609 ^ v11607)
  t289 = (v11613 * v11607)
  t290 = (v11624 >> 0x3c)
  t291 = (v11633 >> 0x20)
  t292 = (v11635 >> (zext<64>(extract<7:0>(v11626)) & 0x3f))
  t293 = (v11600 ^ v11578)
  t294 = (v11649 * v11565)
  t295 = (v11642 ^ v11620)
  t296 = (v11660 * v11607)
  t297 = (v11656 ^ v11667)
  t298 = (v11678 ^ v11671)
  t299 = (v11691 ^ v11687)
  t300 = (v11693 * v11687)
  t301 = (v11704 >> 0x3c)
  t302 = (v11713 >> 0x20)
  t303 = (v11715 >> (zext<64>(extract<7:0>(v11706)) & 0x3f))
  t304 = (v11722 ^ v11700)
  t305 = (v11729 * v11687)
  t306 = (v11736 ^ v11667)
  t307 = (v11747 ^ v11740)
  t308 = (v11771 + v11127)
  t309 = (v11781 - v11773)
  t310 = (v11749 | v11680)
  t311 = concat(0xed9ea7, ((v11813 == 1) ? 0x1 : 0x0))
  t312 = (v11826 ^ v11824)
  t313 = (v11830 * v11824)
  t314 = (v11841 >> 0x3c)
  t315 = (v11850 >> 0x20)
  t316 = (v11852 >> (zext<64>(extract<7:0>(v11843)) & 0x3f))
  t317 = (v11859 ^ v11837)
  t318 = (v11866 * v11824)
  t319 = (v11873 ^ v11667)
  t320 = concat(0x0, ((v11892 == 1) ? 0x1 : 0x0))
  t321 = (v11828 ^ v11932)
  t322 = (v11934 * v11932)
  t323 = (v11945 >> 0x3c)
  t324 = (v11954 >> 0x20)
  t325 = (v11956 >> (zext<64>(extract<7:0>(v11947)) & 0x3f))
  t326 = (v11963 ^ v11941)
  t327 = (v11970 * v11932)
  t328 = (v11977 ^ v11667)
  t329 = (v11999 - v11127)
  t330 = (v12001 - v11454)
  t331 = (v12033 + v12025)
  t332 = (v11773 + v8151)
  t333 = (v12059 + v12051)
  t334 = (0x4 + v12094)
  t335 = (v12098 & v12096)
  t336 = (v12094 >> 0x24)
  t337 = zext<?>(v12122)
  t338 = (v12123 << 0x24)
  t339 = (v12148 | v12100)
  t340 = (v12162 | v10710)
  t341 = (v12177 | v12164)
  t342 = (v12195 | v12184)
  t343 = (v12209 - v12211)
  t344 = (v12213 * v12221)
  t345 = (v12228 + v12211)
  t346 = (v12211 - v12155)
  t347 = (v12259 | v12191)
  t348 = (v12296 * v12251)
  t349 = (v12155 + v12309)
  t350 = -(v12313)
  t351 = (v12309 + v12329)
  t352 = (v12251 - v12333)
  t353 = -(v12381)
  t354 = (v12397 - v12329)
  t355 = (v12381 + v12329)
  t356 = (v12501 - v12499)
  t357 = (v12503 * v12221)
  t358 = (v12522 + v12499)
  t359 = (v12499 - v12492)
  t360 = (v12534 + v12542)
  t361 = (v12544 * v12261)
  t362 = (v12550 - v12492)
  t363 = (v12552 - v12546)
  t364 = (v12560 + v12542)
  t365 = (v12534 - v12546)
  t366 = (v12582 - v12578)
  t367 = (v12590 + v12542)
  t368 = (v12546 + v12492)
  t369 = (v12568 - v12578)
  t370 = (v12606 + v12578)
  t371 = (v12680 + v12672)
  t372 = (v12728 - v12726)
  t373 = (v12730 * v12221)
  t374 = (v12738 + v12726)
  t375 = (v12787 - v12778)
  t376 = (v12808 & v12797)
  t377 = (v12817 >> 0x26)
  t378 = zext<?>(v12837)
  t379 = zext<?>(v12853)
  t380 = (v12797 & v12789)
  t381 = zext<?>(v12877)
  t382 = (v12878 << 0x26)
  t383 = (v12886 | v12862)
  t384 = (v12911 - v12893)
  t385 = (v12785 & v12974)
  t386 = (v12997 >> 0x25)
  t387 = zext<?>(v13008)
  t388 = zext<?>(v13024)
  t389 = (v12789 & v12974)
  t390 = zext<?>(v13048)
  t391 = (v13049 << 0x25)
  t392 = (v13057 | v13033)
  t393 = (v13064 - v12893)
  t394 = (v13142 - v8951)
  t395 = (v13144 + v13152)
  t396 = (v13205 - v13174)
  t397 = (v13207 + v13215)
  t398 = (v13217 * v13219)
  t399 = (v13219 | v13192)
  t400 = (v13225 * v13154)
  t401 = (v13236 - v13232)
  t402 = (v13238 + v9696)
  t403 = (v13154 - v13232)
  t404 = (v13232 + v8995)
  t405 = (v13368 - v13370)
  t406 = (v13372 * v12221)
  t407 = (v13380 + v13370)
  t408 = (v13174 + v13221)
  t409 = (v13422 - v13221)
  t410 = -(v13403)
  t411 = (v13434 + v13215)
  t412 = (v13424 - v13450)
  t413 = (v13454 + v13215)
  t414 = (v13472 * v10710)
  t415 = (v13478 + v13474)
  t416 = (v13474 - v13488)
  t417 = (v13500 + v13492)
  t418 = (v13502 * v13510)
  t419 = (v13492 - v13512)
  t420 = (v13524 + v13516)
  t421 = (v13442 - v13450)
  t422 = (v13516 - v13534)
  t423 = (v13576 + v13568)
  t424 = (v13606 - v12893)
  t425 = (v13462 + v13403)
  t426 = (v13683 + v13675)
  t427 = (v13748 * v13510)
  t428 = (v13756 + v13742)
  t429 = (v13768 - v13760)
  t430 = (v13778 + v13760)
  t431 = (v13813 - v13811)
  t432 = (v13823 + v13815)
  t433 = (v13825 * v13510)
  t434 = (v13837 - v13811)
  t435 = (v13839 - v13833)
  t436 = (v13857 + v13855)
  t437 = (v13811 + v13720)
  t438 = (v13867 + v13833)
  t439 = (v13883 + v13875)
  t440 = (v13918 * v13916)
  t441 = (v13924 + v13916)
  t442 = (v13920 + v13722)
  t443 = (v13944 + v13488)
  t444 = (v13952 + v13512)
  t445 = (v13960 + v13534)
  t446 = (v13992 + v13984)
  t447 = (v13994 + v12075)
  t448 = (v14178 * v14176)
  t449 = (v14184 >> 0x20)
  t450 = (v14193 >> 0x3c)
  t451 = (v14186 >> (zext<64>(extract<7:0>(v14195)) & 0x3f))
  t452 = (v14202 ^ v14180)
  t453 = (v14211 * v14176)
  t454 = (v14218 ^ v14172)
  t455 = (v14174 << 0x30)
  t456 = (v14229 | v14068)
  t457 = (v14243 * v14222)
  t458 = -(v14245)
  t459 = (v14261 * v14222)
  t460 = (v14267 ^ v14172)
  t461 = (v14269 ^ v14263)
  t462 = (v14283 * v14222)
  t463 = (v14289 - v14285)
  t464 = extract<63:56>(v2048)
  t465 = extract<55:48>(v2048)
  t466 = extract<47:40>(v2048)
  t467 = extract<39:32>(v2048)
  t468 = extract<31:24>(v2048)
  t469 = extract<23:16>(v2048)
  t470 = extract<15:8>(v2048)
  t471 = extract<63:56>(v2050)
  t472 = extract<55:48>(v2050)
  t473 = extract<47:40>(v2050)
  t474 = extract<39:32>(v2050)
  t475 = extract<31:24>(v2050)
  t476 = extract<23:16>(v2050)
  t477 = extract<15:8>(v2050)
  t478 = extract<63:56>(v2054)
  t479 = extract<55:48>(v2054)
  t480 = extract<47:40>(v2054)
  t481 = extract<39:32>(v2054)
  t482 = extract<31:24>(v2054)
  t483 = extract<23:16>(v2054)
  t484 = extract<15:8>(v2054)
  t485 = extract<63:56>(v2058)
  t486 = extract<55:48>(v2058)
  t487 = extract<47:40>(v2058)
  t488 = extract<39:32>(v2058)
  t489 = extract<31:24>(v2058)
  t490 = extract<23:16>(v2058)
  t491 = extract<15:8>(v2058)
  t492 = extract<63:56>(v2056)
  t493 = extract<55:48>(v2056)
  t494 = extract<47:40>(v2056)
  t495 = extract<39:32>(v2056)
  t496 = extract<31:24>(v2056)
  t497 = extract<23:16>(v2056)
  t498 = extract<15:8>(v2056)
  t499 = extract<63:56>(v2051)
  t500 = extract<55:48>(v2051)
  t501 = extract<47:40>(v2051)
  t502 = extract<39:32>(v2051)
  t503 = extract<31:24>(v2051)
  t504 = extract<23:16>(v2051)
  t505 = extract<15:8>(v2051)
  t506 = extract<63:56>(v2053)
  t507 = extract<55:48>(v2053)
  t508 = extract<47:40>(v2053)
  t509 = extract<39:32>(v2053)
  t510 = extract<31:24>(v2053)
  t511 = extract<23:16>(v2053)
  t512 = extract<15:8>(v2053)
  t513 = extract<63:56>(v2055)
  t514 = extract<55:48>(v2055)
  t515 = extract<47:40>(v2055)
  t516 = extract<39:32>(v2055)
  t517 = extract<31:24>(v2055)
  t518 = extract<23:16>(v2055)
  t519 = extract<15:8>(v2055)
  t520 = extract<63:56>(v2057)
  t521 = extract<55:48>(v2057)
  t522 = extract<47:40>(v2057)
  t523 = extract<39:32>(v2057)
  t524 = extract<31:24>(v2057)
  t525 = extract<23:16>(v2057)
  t526 = extract<15:8>(v2057)
  t527 = extract<63:56>(v2403)
  t528 = extract<55:48>(v2403)
  t529 = extract<47:40>(v2403)
  t530 = extract<39:32>(v2403)
  t531 = extract<31:24>(v2403)
  t532 = extract<23:16>(v2403)
  t533 = extract<15:8>(v2403)
  t534 = extract<63:56>(v2059)
  t535 = extract<55:48>(v2059)
  t536 = extract<47:40>(v2059)
  t537 = extract<39:32>(v2059)
  t538 = extract<31:24>(v2059)
  t539 = extract<23:16>(v2059)
  t540 = extract<15:8>(v2059)
  t541 = extract<63:56>(v2049)
  t542 = extract<55:48>(v2049)
  t543 = extract<47:40>(v2049)
  t544 = extract<39:32>(v2049)
  t545 = extract<31:24>(v2049)
  t546 = extract<23:16>(v2049)
  t547 = extract<15:8>(v2049)
  t548 = extract<63:56>(v2974)
  t549 = extract<55:48>(v2974)
  t550 = extract<47:40>(v2974)
  t551 = extract<39:32>(v2974)
  t552 = extract<31:24>(v2974)
  t553 = extract<23:16>(v2974)
  t554 = extract<15:8>(v2974)
  t555 = extract<63:56>(v2987)
  t556 = extract<55:48>(v2987)
  t557 = extract<47:40>(v2987)
  t558 = extract<39:32>(v2987)
  t559 = extract<31:24>(v2987)
  t560 = extract<23:16>(v2987)
  t561 = extract<15:8>(v2987)
  t562 = extract<63:56>(v3000)
  t563 = extract<55:48>(v3000)
  t564 = extract<47:40>(v3000)
  t565 = extract<39:32>(v3000)
  t566 = extract<31:24>(v3000)
  t567 = extract<23:16>(v3000)
  t568 = extract<15:8>(v3000)
  t569 = extract<63:56>(v3013)
  t570 = extract<55:48>(v3013)
  t571 = extract<47:40>(v3013)
  t572 = extract<39:32>(v3013)
  t573 = extract<31:24>(v3013)
  t574 = extract<23:16>(v3013)
  t575 = extract<15:8>(v3013)
  t576 = extract<63:56>(v3039)
  t577 = extract<55:48>(v3039)
  t578 = extract<47:40>(v3039)
  t579 = extract<39:32>(v3039)
  t580 = extract<31:24>(v3039)
  t581 = extract<23:16>(v3039)
  t582 = extract<15:8>(v3039)
  t583 = extract<63:56>(v3052)
  t584 = extract<55:48>(v3052)
  t585 = extract<47:40>(v3052)
  t586 = extract<39:32>(v3052)
  t587 = extract<31:24>(v3052)
  t588 = extract<23:16>(v3052)
  t589 = extract<15:8>(v3052)
  t590 = extract<63:56>(v3065)
  t591 = extract<55:48>(v3065)
  t592 = extract<47:40>(v3065)
  t593 = extract<39:32>(v3065)
  t594 = extract<31:24>(v3065)
  t595 = extract<23:16>(v3065)
  t596 = extract<15:8>(v3065)
  t597 = extract<63:56>(v3078)
  t598 = extract<55:48>(v3078)
  t599 = extract<47:40>(v3078)
  t600 = extract<39:32>(v3078)
  t601 = extract<31:24>(v3078)
  t602 = extract<23:16>(v3078)
  t603 = extract<15:8>(v3078)
  t604 = extract<63:56>(v3117)
  t605 = extract<55:48>(v3117)
  t606 = extract<47:40>(v3117)
  t607 = extract<39:32>(v3117)
  t608 = extract<31:24>(v3117)
  t609 = extract<23:16>(v3117)
  t610 = extract<15:8>(v3117)
  t611 = extract<31:0>(v4099)
  t612 = (v4101 & 0x3ffffff)
  t613 = (v4114 & 0x1a8a6c0)
  t614 = (v4117 + v4117)
  t615 = (0x1a8a6c0 + extract<31:0>(v4099))
  t616 = (v4134 & 0x3ffffff)
  t617 = -(v4125)
  t618 = (v4151 + extract<31:0>(v4099))
  t619 = (v4160 + 0x1a8a6c0)
  t620 = (v4169 & 0x3ffffff)
  t621 = extract<31:0>(v4188)
  t622 = (v4195 & 0x3ffffff)
  t623 = (extract<31:0>(v4210) & 0x2446c7c)
  t624 = (v4178 - v4143)
  t625 = (v4143 - v4104)
  t626 = ((extract<31:0>(v4188) + 0x122363e) + zext<?>(v4244))
  t627 = (v4250 - v4217)
  t628 = (v4261 - extract<31:0>(v4240))
  t629 = (v4270 & 0x3ffffff)
  t630 = (v4250 & 0x3ffffff)
  t631 = (extract<31:0>(v4324) & 0x6ec)
  t632 = (v4217 | extract<31:0>(v4240))
  t633 = -(v4339)
  t634 = (v4347 & 0x3ffffff)
  t635 = (extract<31:0>(v4381) & extract<31:0>(v4240))
  t636 = (v4295 - v4303)
  t637 = (extract<31:0>(v4406) | v4383)
  t638 = (v4408 | v4331)
  t639 = (v4303 - v4198)
  t640 = (extract<31:0>(v4432) - v4416)
  t641 = (v4440 + 0xb76)
  t642 = extract<63:56>(v4474)
  t643 = extract<55:48>(v4474)
  t644 = extract<47:40>(v4474)
  t645 = extract<39:32>(v4474)
  t646 = extract<31:24>(v4474)
  t647 = extract<23:16>(v4474)
  t648 = extract<15:8>(v4474)
  t649 = (v5558 - v5565)
  t650 = ((v5573 == 1) ? 0x1 : 0x0)
  t651 = (v5663 - v5670)
  t652 = ((v5678 == 1) ? 0x1 : 0x0)
  t653 = extract<63:56>(v5728)
  t654 = extract<55:48>(v5728)
  t655 = extract<47:40>(v5728)
  t656 = extract<39:32>(v5728)
  t657 = extract<31:24>(v5728)
  t658 = extract<23:16>(v5728)
  t659 = extract<15:8>(v5728)
  t660 = (v5754 - v5761)
  t661 = extract<63:56>(v5828)
  t662 = extract<55:48>(v5828)
  t663 = extract<47:40>(v5828)
  t664 = extract<39:32>(v5828)
  t665 = extract<31:24>(v5828)
  t666 = extract<23:16>(v5828)
  t667 = extract<15:8>(v5828)
  t668 = ((((v5678 == 1) ? 0x1 : 0x0) & ((v5573 == 1) ? 0x1 : 0x0)) & ((v5769 == 1) ? 0x1 : 0x0))
  t669 = zext<?>(v5949)
  t670 = extract<63:56>(v6289)
  t671 = extract<55:48>(v6289)
  t672 = extract<47:40>(v6289)
  t673 = extract<39:32>(v6289)
  t674 = extract<31:24>(v6289)
  t675 = extract<23:16>(v6289)
  t676 = extract<15:8>(v6289)
  t677 = extract<31:0>(v6241)
  t678 = extract<63:56>(v6879)
  t679 = extract<55:48>(v6879)
  t680 = extract<47:40>(v6879)
  t681 = extract<39:32>(v6879)
  t682 = extract<31:24>(v6879)
  t683 = extract<23:16>(v6879)
  t684 = extract<15:8>(v6879)
  t685 = extract<63:56>(v7115)
  t686 = extract<55:48>(v7115)
  t687 = extract<47:40>(v7115)
  t688 = extract<39:32>(v7115)
  t689 = extract<31:24>(v7115)
  t690 = extract<23:16>(v7115)
  t691 = extract<15:8>(v7115)
  t692 = extract<63:56>(v7159)
  t693 = extract<55:48>(v7159)
  t694 = extract<47:40>(v7159)
  t695 = extract<39:32>(v7159)
  t696 = extract<31:24>(v7159)
  t697 = extract<23:16>(v7159)
  t698 = extract<15:8>(v7159)
  t699 = extract<63:56>(v7208)
  t700 = extract<55:48>(v7208)
  t701 = extract<47:40>(v7208)
  t702 = extract<39:32>(v7208)
  t703 = extract<31:24>(v7208)
  t704 = extract<23:16>(v7208)
  t705 = extract<15:8>(v7208)
  t706 = extract<31:0>(v7368)
  t707 = ((((v5573 == 1) ? 0x1 : 0x0) & ((v5769 == 1) ? 0x1 : 0x0)) & ((v5678 == 1) ? 0x1 : 0x0))
  t708 = zext<?>(v7407)
  t709 = extract<63:56>(v7271)
  t710 = extract<55:48>(v7271)
  t711 = extract<47:40>(v7271)
  t712 = extract<39:32>(v7271)
  t713 = extract<31:24>(v7271)
  t714 = extract<23:16>(v7271)
  t715 = extract<15:8>(v7271)
  t716 = (extract<31:0>(v7598) & 0x18d05)
  t717 = (v7582 - v7566)
  t718 = (extract<31:0>(v7591) + zext<?>(v7615))
  t719 = (v7582 - v7630)
  t720 = (v7621 - (v7605 + zext<?>(v7639)))
  t721 = (v7645 + 0xc682)
  t722 = extract<63:56>(v7753)
  t723 = extract<55:48>(v7753)
  t724 = extract<47:40>(v7753)
  t725 = extract<39:32>(v7753)
  t726 = extract<31:24>(v7753)
  t727 = extract<23:16>(v7753)
  t728 = extract<15:8>(v7753)
  t729 = extract<63:56>(v8124)
  t730 = extract<55:48>(v8124)
  t731 = extract<47:40>(v8124)
  t732 = extract<39:32>(v8124)
  t733 = extract<31:24>(v8124)
  t734 = extract<23:16>(v8124)
  t735 = extract<15:8>(v8124)
  t736 = extract<63:56>(v8164)
  t737 = extract<55:48>(v8164)
  t738 = extract<47:40>(v8164)
  t739 = extract<39:32>(v8164)
  t740 = extract<31:24>(v8164)
  t741 = extract<23:16>(v8164)
  t742 = extract<15:8>(v8164)
  t743 = extract<63:56>(v8177)
  t744 = extract<55:48>(v8177)
  t745 = extract<47:40>(v8177)
  t746 = extract<39:32>(v8177)
  t747 = extract<31:24>(v8177)
  t748 = extract<23:16>(v8177)
  t749 = extract<15:8>(v8177)
  t750 = extract<63:56>(v8299)
  t751 = extract<55:48>(v8299)
  t752 = extract<47:40>(v8299)
  t753 = extract<39:32>(v8299)
  t754 = extract<31:24>(v8299)
  t755 = extract<23:16>(v8299)
  t756 = extract<15:8>(v8299)
  t757 = extract<63:56>(v8312)
  t758 = extract<55:48>(v8312)
  t759 = extract<47:40>(v8312)
  t760 = extract<39:32>(v8312)
  t761 = extract<31:24>(v8312)
  t762 = extract<23:16>(v8312)
  t763 = extract<15:8>(v8312)
  t764 = extract<63:56>(v8338)
  t765 = extract<55:48>(v8338)
  t766 = extract<47:40>(v8338)
  t767 = extract<39:32>(v8338)
  t768 = extract<31:24>(v8338)
  t769 = extract<23:16>(v8338)
  t770 = extract<15:8>(v8338)
  t771 = extract<63:56>(v8351)
  t772 = extract<55:48>(v8351)
  t773 = extract<47:40>(v8351)
  t774 = extract<39:32>(v8351)
  t775 = extract<31:24>(v8351)
  t776 = extract<23:16>(v8351)
  t777 = extract<15:8>(v8351)
  t778 = extract<63:56>(v8377)
  t779 = extract<55:48>(v8377)
  t780 = extract<47:40>(v8377)
  t781 = extract<39:32>(v8377)
  t782 = extract<31:24>(v8377)
  t783 = extract<23:16>(v8377)
  t784 = extract<15:8>(v8377)
  t785 = extract<63:56>(v8390)
  t786 = extract<55:48>(v8390)
  t787 = extract<47:40>(v8390)
  t788 = extract<39:32>(v8390)
  t789 = extract<31:24>(v8390)
  t790 = extract<23:16>(v8390)
  t791 = extract<15:8>(v8390)
  t792 = extract<63:56>(v8403)
  t793 = extract<55:48>(v8403)
  t794 = extract<47:40>(v8403)
  t795 = extract<39:32>(v8403)
  t796 = extract<31:24>(v8403)
  t797 = extract<23:16>(v8403)
  t798 = extract<15:8>(v8403)
  t799 = extract<63:56>(v8416)
  t800 = extract<55:48>(v8416)
  t801 = extract<47:40>(v8416)
  t802 = extract<39:32>(v8416)
  t803 = extract<31:24>(v8416)
  t804 = extract<23:16>(v8416)
  t805 = extract<15:8>(v8416)
  t806 = extract<63:56>(v8429)
  t807 = extract<55:48>(v8429)
  t808 = extract<47:40>(v8429)
  t809 = extract<39:32>(v8429)
  t810 = extract<31:24>(v8429)
  t811 = extract<23:16>(v8429)
  t812 = extract<15:8>(v8429)
  t813 = extract<63:56>(v8816)
  t814 = extract<55:48>(v8816)
  t815 = extract<47:40>(v8816)
  t816 = extract<39:32>(v8816)
  t817 = extract<31:24>(v8816)
  t818 = extract<23:16>(v8816)
  t819 = extract<15:8>(v8816)
  t820 = (extract<31:0>(v9328) * 0x7fffe51)
  t821 = (extract<31:0>(v9344) * 0x1cb748f)
  t822 = (v9468 + v9463)
  t823 = (extract<31:0>(v9482) + v9473)
  t824 = (extract<31:0>(v9498) * 0x4ee469d)
  t825 = (extract<31:0>(v9510) + v9505)
  t826 = (v9517 + v9489)
  t827 = (v9388 - v9412)
  t828 = (v9419 - v9412)
  t829 = ((extract<31:0>(v9568) + v9526) + zext<?>(v9572))
  t830 = (v9578 << 0x12)
  t831 = (extract<31:0>(v9596) | v9605)
  t832 = (v9578 << 0x11)
  t833 = (v9613 & 0x138ff51)
  t834 = (v9537 - v9637)
  t835 = ((extract<31:0>(v9546) + v9621) + zext<?>(v9641))
  t836 = (v9537 - v9656)
  t837 = (v9647 - (v9629 + zext<?>(v9665)))
  t838 = (v9671 + 0x49c7fa8)
  t839 = extract<63:56>(v9696)
  t840 = extract<55:48>(v9696)
  t841 = extract<47:40>(v9696)
  t842 = extract<39:32>(v9696)
  t843 = extract<31:24>(v9696)
  t844 = extract<23:16>(v9696)
  t845 = extract<15:8>(v9696)
  t846 = extract<63:56>(v10544)
  t847 = extract<55:48>(v10544)
  t848 = extract<47:40>(v10544)
  t849 = extract<39:32>(v10544)
  t850 = extract<31:24>(v10544)
  t851 = extract<23:16>(v10544)
  t852 = extract<15:8>(v10544)
  t853 = (v10639 - v10646)
  t854 = (extract<31:0>(v10665) & extract<31:0>(v10586))
  t855 = extract<63:56>(v10710)
  t856 = extract<55:48>(v10710)
  t857 = extract<47:40>(v10710)
  t858 = extract<39:32>(v10710)
  t859 = extract<31:24>(v10709)
  t860 = extract<23:16>(v10709)
  t861 = extract<15:8>(v10709)
  t862 = (extract<31:0>(v11005) & 0x1)
  t863 = extract<63:56>(v11048)
  t864 = extract<55:48>(v11048)
  t865 = extract<47:40>(v11048)
  t866 = extract<39:32>(v11048)
  t867 = extract<31:24>(v11047)
  t868 = extract<23:16>(v11047)
  t869 = extract<15:8>(v11047)
  t870 = extract<63:56>(v11077)
  t871 = extract<55:48>(v11077)
  t872 = extract<47:40>(v11077)
  t873 = extract<39:32>(v11077)
  t874 = extract<31:24>(v11077)
  t875 = extract<23:16>(v11077)
  t876 = extract<15:8>(v11077)
  t877 = (v11877 - v11884)
  t878 = extract<63:56>(v11981)
  t879 = extract<55:48>(v11981)
  t880 = extract<47:40>(v11981)
  t881 = extract<39:32>(v11981)
  t882 = extract<31:24>(v11981)
  t883 = extract<23:16>(v11981)
  t884 = extract<15:8>(v11981)
  t885 = extract<63:56>(v12075)
  t886 = extract<55:48>(v12075)
  t887 = extract<47:40>(v12075)
  t888 = extract<39:32>(v12075)
  t889 = extract<31:24>(v12075)
  t890 = extract<23:16>(v12075)
  t891 = extract<15:8>(v12075)
  t892 = (v12100 - 0x4)
  t893 = (extract<31:0>(v12107) + zext<?>(v12116))
  t894 = extract<63:56>(v12232)
  t895 = extract<55:48>(v12232)
  t896 = extract<47:40>(v12232)
  t897 = extract<39:32>(v12232)
  t898 = extract<31:24>(v12232)
  t899 = extract<23:16>(v12232)
  t900 = extract<15:8>(v12232)
  t901 = extract<63:56>(v12261)
  t902 = extract<55:48>(v12261)
  t903 = extract<47:40>(v12261)
  t904 = extract<39:32>(v12261)
  t905 = extract<31:24>(v12261)
  t906 = extract<23:16>(v12261)
  t907 = extract<15:8>(v12261)
  t908 = extract<63:56>(v12466)
  t909 = extract<55:48>(v12466)
  t910 = extract<47:40>(v12466)
  t911 = extract<39:32>(v12466)
  t912 = extract<31:24>(v12466)
  t913 = extract<23:16>(v12466)
  t914 = extract<15:8>(v12466)
  t915 = extract<63:56>(v12456)
  t916 = extract<55:48>(v12456)
  t917 = extract<47:40>(v12456)
  t918 = extract<39:32>(v12456)
  t919 = extract<31:24>(v12456)
  t920 = extract<23:16>(v12456)
  t921 = extract<15:8>(v12456)
  t922 = extract<63:56>(v12221)
  t923 = extract<55:48>(v12221)
  t924 = extract<47:40>(v12221)
  t925 = extract<39:32>(v12221)
  t926 = extract<31:24>(v12221)
  t927 = extract<23:16>(v12221)
  t928 = extract<15:8>(v12221)
  t929 = extract<63:56>(v12694)
  t930 = extract<55:48>(v12694)
  t931 = extract<47:40>(v12694)
  t932 = extract<39:32>(v12694)
  t933 = extract<31:24>(v12694)
  t934 = extract<23:16>(v12694)
  t935 = extract<15:8>(v12694)
  t936 = extract<63:56>(v12713)
  t937 = extract<55:48>(v12713)
  t938 = extract<47:40>(v12713)
  t939 = extract<39:32>(v12713)
  t940 = extract<31:24>(v12713)
  t941 = extract<23:16>(v12713)
  t942 = extract<15:8>(v12713)
  t943 = extract<63:56>(v12742)
  t944 = extract<55:48>(v12742)
  t945 = extract<47:40>(v12742)
  t946 = extract<39:32>(v12742)
  t947 = extract<31:24>(v12742)
  t948 = extract<23:16>(v12742)
  t949 = extract<15:8>(v12742)
  t950 = extract<63:56>(v12526)
  t951 = extract<55:48>(v12526)
  t952 = extract<47:40>(v12526)
  t953 = extract<39:32>(v12526)
  t954 = extract<31:24>(v12526)
  t955 = extract<23:16>(v12526)
  t956 = extract<15:8>(v12526)
  t957 = extract<31:0>(v12819)
  t958 = (extract<31:0>(v12819) + zext<?>(v12847))
  t959 = (v12810 - v12862)
  t960 = (v12853 - (v12837 + zext<?>(v12871)))
  t961 = extract<31:0>(v12999)
  t962 = (extract<31:0>(v12999) + zext<?>(v13018))
  t963 = (v12983 - v13033)
  t964 = (v13024 - (v13008 + zext<?>(v13042)))
  t965 = extract<63:56>(v13121)
  t966 = extract<55:48>(v13121)
  t967 = extract<47:40>(v13121)
  t968 = extract<39:32>(v13121)
  t969 = extract<31:24>(v13121)
  t970 = extract<23:16>(v13121)
  t971 = extract<15:8>(v13121)
  t972 = extract<63:56>(v13296)
  t973 = extract<55:48>(v13296)
  t974 = extract<47:40>(v13296)
  t975 = extract<39:32>(v13296)
  t976 = extract<31:24>(v13296)
  t977 = extract<23:16>(v13296)
  t978 = extract<15:8>(v13296)
  t979 = extract<63:56>(v13384)
  t980 = extract<55:48>(v13384)
  t981 = extract<47:40>(v13384)
  t982 = extract<39:32>(v13384)
  t983 = extract<31:24>(v13384)
  t984 = extract<23:16>(v13384)
  t985 = extract<15:8>(v13384)
  t986 = extract<63:56>(v13403)
  t987 = extract<55:48>(v13403)
  t988 = extract<47:40>(v13403)
  t989 = extract<39:32>(v13403)
  t990 = extract<31:24>(v13403)
  t991 = extract<23:16>(v13403)
  t992 = extract<15:8>(v13403)
  t993 = extract<63:56>(v13620)
  t994 = extract<55:48>(v13620)
  t995 = extract<47:40>(v13620)
  t996 = extract<39:32>(v13620)
  t997 = extract<31:24>(v13620)
  t998 = extract<23:16>(v13620)
  t999 = extract<15:8>(v13620)
  t1000 = extract<63:56>(v13699)
  t1001 = extract<55:48>(v13699)
  t1002 = extract<47:40>(v13699)
  t1003 = extract<39:32>(v13699)
  t1004 = extract<31:24>(v13699)
  t1005 = extract<23:16>(v13699)
  t1006 = extract<15:8>(v13699)
  t1007 = extract<63:56>(v13792)
  t1008 = extract<55:48>(v13792)
  t1009 = extract<47:40>(v13792)
  t1010 = extract<39:32>(v13792)
  t1011 = extract<31:24>(v13792)
  t1012 = extract<23:16>(v13792)
  t1013 = extract<15:8>(v13792)
  t1014 = extract<63:56>(v13897)
  t1015 = extract<55:48>(v13897)
  t1016 = extract<47:40>(v13897)
  t1017 = extract<39:32>(v13897)
  t1018 = extract<31:24>(v13897)
  t1019 = extract<23:16>(v13897)
  t1020 = extract<15:8>(v13897)
  t1021 = extract<63:56>(v14050)
  t1022 = extract<55:48>(v14050)
  t1023 = extract<47:40>(v14050)
  t1024 = extract<39:32>(v14050)
  t1025 = extract<31:24>(v14050)
  t1026 = extract<23:16>(v14050)
  t1027 = extract<15:8>(v14050)
  t1028 = extract<63:56>(v14058)
  t1029 = extract<55:48>(v14058)
  t1030 = extract<47:40>(v14058)
  t1031 = extract<39:32>(v14058)
  t1032 = extract<31:24>(v14058)
  t1033 = extract<23:16>(v14058)
  t1034 = extract<15:8>(v14058)
  t1035 = extract<63:56>(v14090)
  t1036 = extract<55:48>(v14090)
  t1037 = extract<47:40>(v14090)
  t1038 = extract<39:32>(v14090)
  t1039 = extract<31:24>(v14090)
  t1040 = extract<23:16>(v14090)
  t1041 = extract<15:8>(v14090)
  t1042 = extract<63:56>(v14088)
  t1043 = extract<55:48>(v14088)
  t1044 = extract<47:40>(v14088)
  t1045 = extract<39:32>(v14088)
  t1046 = extract<31:24>(v14088)
  t1047 = extract<23:16>(v14088)
  t1048 = extract<15:8>(v14088)
  t1049 = extract<7:0>(v14236)
  t1050 = (0x2 * extract<7:0>(v14236))
  t1051 = (0x3 * extract<7:0>(v14236))
  t1052 = (0x4 * extract<7:0>(v14236))
  t1053 = (0x5 * extract<7:0>(v14236))
  t1054 = (0x6 * extract<7:0>(v14236))
  t1055 = (0x7 * extract<7:0>(v14236))
  t1056 = (0x8 * extract<7:0>(v14236))
  t1057 = (0x9 * extract<7:0>(v14236))
  t1058 = (0xa * extract<7:0>(v14236))
  t1059 = (0xb * extract<7:0>(v14236))
  t1060 = (0xc * extract<7:0>(v14236))
  t1061 = (0xd * extract<7:0>(v14236))
  t1062 = (0xe * extract<7:0>(v14236))
  t1063 = (0xf * extract<7:0>(v14236))
  t1064 = (0x10 * extract<7:0>(v14236))
  t1065 = (0x11 * extract<7:0>(v14236))
  t1066 = (0x12 * extract<7:0>(v14236))
  t1067 = (0x13 * extract<7:0>(v14236))
  t1068 = (0x14 * extract<7:0>(v14236))
  t1069 = (0x15 * extract<7:0>(v14236))
  t1070 = (0x16 * extract<7:0>(v14236))
  t1071 = (0x17 * extract<7:0>(v14236))
  t1072 = (0x18 * extract<7:0>(v14236))
  t1073 = (0x19 * extract<7:0>(v14236))
  t1074 = (0x1a * extract<7:0>(v14236))
  t1075 = (0x1b * extract<7:0>(v14236))
  t1076 = (0x1c * extract<7:0>(v14236))
  t1077 = (0x1d * extract<7:0>(v14236))
  t1078 = (0x1e * extract<7:0>(v14236))
  t1079 = (0x1f * extract<7:0>(v14236))
  t1080 = (0x20 * extract<7:0>(v14236))
  t1081 = (0x21 * extract<7:0>(v14236))
  t1082 = (0x22 * extract<7:0>(v14236))
  t1083 = (0x23 * extract<7:0>(v14236))
  t1084 = (0x24 * extract<7:0>(v14236))
  t1085 = (0x25 * extract<7:0>(v14236))
  t1086 = (0x26 * extract<7:0>(v14236))
  t1087 = (0x27 * extract<7:0>(v14236))
  t1088 = (0x28 * extract<7:0>(v14236))
  t1089 = (0x29 * extract<7:0>(v14236))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142728b01: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426cd03b: mov rbp, rsp
    rbp = v2770;

    // 0x1426cd045: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1426cd04d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1426cd059: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1426cd071: mov rsi, rcx
    rsi = v2818;

    // 0x1426cd07b: mov rbx, rcx
    rbx = v2827;

    // 0x1426cd09a: mov r11, rsi
    r11 = v2825;

    // 0x1426cd0c1: mov r13, rdi
    r13 = v2899;

    // 0x1426cd0cb: mov r15, rdi
    r15 = v2903;

    // 0x1426cd0d4: sub r9, r10
    r9 = v2915;

    // 0x1426cd0da: mov rsi, rdx
    rsi = v2792;

    // 0x1426cd0dd: add r8, r10
    r8 = v2931;

    // 0x1426cd0e4: add r8, r9
    r8 = v2941;

    // 0x1426cd0e7: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x1426cd0f2: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1426cd0fe: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x1426cd10a: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1426cd116: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1426cd125: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1426cd134: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x1426cd143: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1426cd152: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1426cd161: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x1426cd18e: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1426cd1ca: mov rax, r8
    rax = v3138;

    // 0x1426cd1cd: mov r8, rdx
    r8 = v3147;

    // 0x1426cd1ef: mov r8, r9
    r8 = v3134;

    // 0x1426cd213: or r8, r9
    r8 = v3238;

    // 0x1426cd227: add r8, rcx
    r8 = v3268;

    // 0x1426cd22a: sub rdi, rcx
    rdi = v3298;

    // 0x1426cd257: or rcx, r11
    rcx = v3373;

    // 0x1426cd262: imul rdi, rcx
    rdi = v3409;

    // 0x1426cd2d2: mov r10, rax
    r10 = v3553;

    // 0x1426cd2d5: xor r10, r9
    r10 = v3555;

    // 0x1426cd2dc: mov rcx, r10
    rcx = v3566;

    // 0x1426cd2e3: mov rdi, r10
    rdi = v3566;

    // 0x1426cd2fe: mov r10, rax
    r10 = v3553;

    // 0x1426cd301: xor r10, r9
    r10 = v3606;

    // 0x1426cd308: mov rcx, r10
    rcx = v3617;

    // 0x1426cd30f: mov rdx, r10
    rdx = v3617;

    // 0x1426cd323: mov r8, rdx
    r8 = v3653;

    // 0x1426cd33d: mov r10, rax
    r10 = v3553;

    // 0x1426cd340: mov rdx, rax
    rdx = v3553;

    // 0x1426cd347: xor r10, rdi
    r10 = v3675;

    // 0x1426cd34e: mov rcx, r10
    rcx = v3699;

    // 0x1426cd355: mov r11, r10
    r11 = v3699;

    // 0x1426cd369: mov rbx, r8
    rbx = v3664;

    // 0x1426cd399: or rcx, r9
    rcx = v3668;

    // 0x1426cd3af: mov r10, rdx
    r10 = v3679;

    // 0x1426cd3b2: xor r10, r9
    r10 = v3810;

    // 0x1426cd3b9: mov rcx, r10
    rcx = v3821;

    // 0x1426cd3c0: mov r11, r10
    r11 = v3821;

    // 0x1426cd3f1: mov r10, qword ptr [rbp - 0x20]
    r10 = v2831;

    // 0x1426cd3f9: imul rcx, rax
    rcx = v3898;

    // 0x1426cd3fd: mov rdx, rax
    rdx = v3889;

    // 0x1426cd41f: mov r11, qword ptr [rbp - 0x18]
    r11 = v2939;

    // 0x1426cd431: imul rdi, rcx
    rdi = v3944;

    // 0x1426cd45a: mov r8, r10
    r8 = v3896;

    // 0x1426cd460: imul r9, rdx
    r9 = v4023;

    // 0x1426cd46b: imul rdi, rcx
    rdi = v4050;

    // 0x1426cd481: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3013;

    // 0x1426cd488: mov r11d, r10d
    r11 = t1;

    // 0x1426cd48b: and r11d, ebx
    r11 = t2;

    // 0x1426cd494: mov ecx, r10d
    rcx = t3;

    // 0x1426cd497: and ecx, r15d
    rcx = t4;

    // 0x1426cd49a: add ecx, ecx
    rcx = t5;

    // 0x1426cd49c: add r15d, r10d
    r15 = t6;

    // 0x1426cd49f: and r15d, ebx
    r15 = t7;

    // 0x1426cd4a2: neg ecx
    rcx = t8;

    // 0x1426cd4a4: add ecx, r10d
    rcx = t9;

    // 0x1426cd4a7: add ecx, 0x1a8a6c0
    rcx = t10;

    // 0x1426cd4ad: and ecx, ebx
    rcx = t11;

    // 0x1426cd4af: mov rsi, r10
    rsi = v4099;

    // 0x1426cd4b2: shr rsi, 0x1a
    rsi = t12;

    // 0x1426cd4b6: mov edi, esi
    rdi = t13;

    // 0x1426cd4b8: and edi, ebx
    rdi = t14;

    // 0x1426cd4ba: mov r9, r10
    r9 = v4099;

    // 0x1426cd4bd: mov rax, r10
    rax = v4099;

    // 0x1426cd4c0: shr r9, 0x19
    r9 = t15;

    // 0x1426cd4c4: and r9d, 0x2446c7c
    r9 = t16;

    // 0x1426cd4d1: seta r10b
    r10 = t17;

    // 0x1426cd4d8: adc esi, 0x122363e
    rsi = t18;

    // 0x1426cd4de: mov r11d, esi
    r11 = t18;

    // 0x1426cd4e1: sub r11d, r9d
    r11 = t19;

    // 0x1426cd4e4: sub r11d, r10d
    r11 = t20;

    // 0x1426cd4e7: mov r15d, r11d
    r15 = t20;

    // 0x1426cd4ea: shl r11, 0x1a
    r11 = t21;

    // 0x1426cd4ee: or rcx, r11
    rcx = t22;

    // 0x1426cd4f1: and r15d, ebx
    r15 = t23;

    // 0x1426cd4f4: and esi, ebx
    rsi = t24;

    // 0x1426cd4f6: mov r11, rax
    r11 = v4208;

    // 0x1426cd4f9: shr r11, 0x34
    r11 = t25;

    // 0x1426cd4fd: mov rbx, rax
    rbx = v4208;

    // 0x1426cd500: mov r13, rax
    r13 = v4208;

    // 0x1426cd503: shr rbx, 0x33
    rbx = t26;

    // 0x1426cd507: and ebx, 0x6ec
    rbx = t27;

    // 0x1426cd50d: or r9d, r10d
    r9 = t28;

    // 0x1426cd510: neg r9d
    r9 = t29;

    // 0x1426cd524: sete r12b
    r12 = t30;

    // 0x1426cd528: and r12d, r10d
    r12 = t31;

    // 0x1426cd531: seta r9b
    r9 = t32;

    // 0x1426cd535: or r9d, r12d
    r9 = t33;

    // 0x1426cd538: or r9d, ebx
    r9 = t34;

    // 0x1426cd53d: adc r11w, 0
    r11 = t35;

    // 0x1426cd542: sub r11d, r9d
    r11 = t36;

    // 0x1426cd54f: and rax, rcx
    rax = t37;

    // 0x1426cd552: add r11d, 0xb76
    r11 = t38;

    // 0x1426cd559: shl r11, 0x34
    r11 = t39;

    // 0x1426cd55d: or rax, r11
    rax = t40;

    // 0x1426cd574: mov rdi, r8
    rdi = v4025;

    // 0x1426cd577: mov rsi, r8
    rsi = v4025;

    // 0x1426cd59a: mov r9, rdi
    r9 = v4532;

    // 0x1426cd5aa: imul rax, qword ptr [rbp - 0x40]
    rax = v4515;

    // 0x1426cd5b2: imul rdi, rdx
    rdi = v4544;

    // 0x1426cd5c9: mov r8, qword ptr [rbp - 0x30]
    r8 = v2901;

    // 0x1426cd5e1: sub rdx, rcx
    rdx = v4609;

    // 0x1426cd5f5: add rax, rcx
    rax = v4635;

    // 0x1426cd5f8: mov r15, qword ptr [rbp - 0x88]
    r15 = v3923;

    // 0x1426cd603: add rax, rsi
    rax = v4643;

    // 0x1426cd624: mov r10, r14
    r10 = v2807;

    // 0x1426cd637: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2794;

    // 0x1426cd63b: mov rcx, rdi
    rcx = v4714;

    // 0x1426cd64c: mov rax, rcx
    rax = v4718;

    // 0x1426cd652: mov rsi, rax
    rsi = v4729;

    // 0x1426cd67b: add rax, rsi
    rax = v4734;

    // 0x1426cd68d: add r8, r8
    r8 = v4786;

    // 0x1426cd69a: lea rcx, [rax + rsi]
    rcx = v4801;

    // 0x1426cd69e: mov rdi, rcx
    rdi = v4803;

    // 0x1426cd6a1: sub rcx, r8
    rcx = v4803;

    // 0x1426cd6a4: mov r8, rax
    r8 = v4768;

    // 0x1426cd6f0: add r9, r11
    r9 = v4933;

    // 0x1426cd6f3: mov rcx, rdx
    rcx = v4915;

    // 0x1426cd713: mov r11, rcx
    r11 = v4971;

    // 0x1426cd724: mov r9, qword ptr [rbp - 0x90]
    r9 = v3134;

    // 0x1426cd72b: mov rdi, r9
    rdi = v4987;

    // 0x1426cd72e: xor rdi, rdx
    rdi = v4985;

    // 0x1426cd735: mov rcx, rdi
    rcx = v4998;

    // 0x1426cd73c: mov rsi, rdi
    rsi = v4998;

    // 0x1426cd746: add r11, rax
    r11 = v4979;

    // 0x1426cd761: mov rdi, r9
    rdi = v4987;

    // 0x1426cd764: xor rdi, rdx
    rdi = v5057;

    // 0x1426cd76b: mov rcx, rdi
    rcx = v5068;

    // 0x1426cd772: mov rax, rdi
    rax = v5068;

    // 0x1426cd79d: mov rdi, r9
    rdi = v4987;

    // 0x1426cd7a0: mov r11, r9
    r11 = v4987;

    // 0x1426cd7a3: xor rdi, rsi
    rdi = v5124;

    // 0x1426cd7aa: mov rcx, rdi
    rcx = v5137;

    // 0x1426cd7b1: mov r9, rdi
    r9 = v5137;

    // 0x1426cd818: add r15, r8
    r15 = v5246;

    // 0x1426cd82e: mov rdi, r11
    rdi = v5128;

    // 0x1426cd831: xor rdi, rdx
    rdi = v5272;

    // 0x1426cd838: mov rcx, rdi
    rcx = v5283;

    // 0x1426cd83f: mov r9, rdi
    r9 = v5283;

    // 0x1426cd86a: mov r14, rax
    r14 = v5344;

    // 0x1426cd87b: mov r9, r13
    r9 = v4322;

    // 0x1426cd87e: mov rsi, r13
    rsi = v4322;

    // 0x1426cd881: xor rsi, rdx
    rsi = t41;

    // 0x1426cd884: imul rsi, rdx
    rsi = t42;

    // 0x1426cd888: mov rcx, rsi
    rcx = v5377;

    // 0x1426cd88b: shr rcx, 0x3c
    rcx = t43;

    // 0x1426cd88f: mov rax, rsi
    rax = v5377;

    // 0x1426cd892: shr rax, 0x20
    rax = t44;

    // 0x1426cd896: shr rax, cl
    rax = t45;

    // 0x1426cd899: xor rax, rsi
    rax = t46;

    // 0x1426cd8a6: mov rdi, r13
    rdi = v4322;

    // 0x1426cd8a9: xor rdi, rsi
    rdi = t47;

    // 0x1426cd8ac: imul rdi, rsi
    rdi = t48;

    // 0x1426cd8b0: mov rcx, rdi
    rcx = v5424;

    // 0x1426cd8b3: shr rcx, 0x3c
    rcx = t49;

    // 0x1426cd8b7: mov r11, rdi
    r11 = v5424;

    // 0x1426cd8ba: shr r11, 0x20
    r11 = t50;

    // 0x1426cd8be: shr r11, cl
    r11 = t51;

    // 0x1426cd8c1: imul rax, rdx
    rax = t52;

    // 0x1426cd8c5: xor r11, rdi
    r11 = t53;

    // 0x1426cd8c8: imul r11, rsi
    r11 = t54;

    // 0x1426cd8cc: mov rcx, r14
    rcx = v5351;

    // 0x1426cd8cf: or rcx, qword ptr [rbp - 0x98]
    rcx = v2866;

    // 0x1426cd8e8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2901;

    // 0x1426cd8f3: sub r8, r15
    r8 = v5242;

    // 0x1426cd900: add r13, r8
    r13 = v5531;

    // 0x1426cd90e: xor r11, rax
    r11 = t55;

    // 0x1426cd931: sete r15b
    r15 = t56;

    // 0x1426cd943: mov r11, r9
    r11 = v5366;

    // 0x1426cd946: mov rsi, r9
    rsi = v5366;

    // 0x1426cd949: xor rsi, rdx
    rsi = t57;

    // 0x1426cd94c: imul rsi, rdx
    rsi = t58;

    // 0x1426cd950: mov rcx, rsi
    rcx = v5600;

    // 0x1426cd953: shr rcx, 0x3c
    rcx = t59;

    // 0x1426cd957: mov rdi, rsi
    rdi = v5600;

    // 0x1426cd95a: shr rdi, 0x20
    rdi = t60;

    // 0x1426cd95e: shr rdi, cl
    rdi = t61;

    // 0x1426cd961: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3431;

    // 0x1426cd965: mov r9, qword ptr [rbp - 0x68]
    r9 = v3467;

    // 0x1426cd96e: xor rdi, rsi
    rdi = t62;

    // 0x1426cd971: imul rdi, rdx
    rdi = t63;

    // 0x1426cd975: xor rdi, rax
    rdi = t64;

    // 0x1426cd985: sete bl
    rbx = t65;

    // 0x1426cd995: mov rsi, r11
    rsi = v5589;

    // 0x1426cd998: xor rsi, rdx
    rsi = t66;

    // 0x1426cd99b: imul rsi, rdx
    rsi = t67;

    // 0x1426cd99f: mov rcx, rsi
    rcx = v5697;

    // 0x1426cd9a2: shr rcx, 0x3c
    rcx = t68;

    // 0x1426cd9a6: mov rdi, rsi
    rdi = v5697;

    // 0x1426cd9a9: shr rdi, 0x20
    rdi = t69;

    // 0x1426cd9ad: shr rdi, cl
    rdi = t70;

    // 0x1426cd9ba: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3078;

    // 0x1426cd9c1: mov r10, qword ptr [rbp - 0x50]
    r10 = v3985;

    // 0x1426cd9c9: xor rdi, rsi
    rdi = t71;

    // 0x1426cd9cc: imul rdi, rdx
    rdi = t72;

    // 0x1426cd9d0: xor rdi, rax
    rdi = t73;

    // 0x1426cd9e0: sete r9b
    r9 = t74;

    // 0x1426cd9f2: mov rsi, r11
    rsi = v5589;

    // 0x1426cd9f5: xor rsi, rdx
    rsi = t75;

    // 0x1426cd9f8: imul rsi, rdx
    rsi = t76;

    // 0x1426cd9fc: mov rcx, rsi
    rcx = v5788;

    // 0x1426cd9ff: shr rcx, 0x3c
    rcx = t77;

    // 0x1426cda03: mov rdi, rsi
    rdi = v5788;

    // 0x1426cda06: shr rdi, 0x20
    rdi = t78;

    // 0x1426cda0a: shr rdi, cl
    rdi = t79;

    // 0x1426cda0d: xor rdi, rsi
    rdi = t80;

    // 0x1426cda10: imul rdi, rdx
    rdi = t81;

    // 0x1426cda14: xor rdi, rax
    rdi = t82;

    // 0x1426cda1b: lea rax, [r8 + rdi]
    rax = v5828;

    // 0x1426cda1f: sub rax, r13
    rax = v5846;

    // 0x1426cda2c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3553;

    // 0x1426cda30: xor rsi, rdx
    rsi = v5856;

    // 0x1426cda37: mov rcx, rsi
    rcx = v5867;

    // 0x1426cda3e: mov rdi, rsi
    rdi = v5867;

    // 0x1426cda52: add r14, rax
    r14 = t83;

    // 0x1426cda64: and bl, r15b
    rbx = t84;

    // 0x1426cda67: and bl, r9b
    rbx = t85;

    // 0x1426cda6a: movzx eax, bl
    rax = t86;

    // 0x1426cda6d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2901;

    // 0x1426cda82: lea rax, [r8 + rdi]
    rax = v5917;

    // 0x1426cda86: mov rdx, r13
    rdx = v5554;

    // 0x1426cda90: sub rax, r13
    rax = v5988;

    // 0x1426cda93: sub rax, r14
    rax = v6003;

    // 0x1426cdaa3: mov rax, qword ptr [rbp - 0x38]
    rax = v3904;

    // 0x1426cdabc: sub r8, rcx
    r8 = v5523;

    // 0x1426cdabf: sub r8, r13
    r8 = v6066;

    // 0x1426cdacc: add r12, r8
    r12 = v6082;

    // 0x1426cdad9: mov r8, qword ptr [rbp - 0x10]
    r8 = v2794;

    // 0x1426cdadd: mov rax, r8
    rax = v6094;

    // 0x1426cdae0: xor rax, r9
    rax = v6092;

    // 0x1426cdae7: mov rcx, rax
    rcx = v6105;

    // 0x1426cdaee: mov rdx, rax
    rdx = v6105;

    // 0x1426cdb05: mov rax, r8
    rax = v6094;

    // 0x1426cdb08: xor rax, rdi
    rax = v6141;

    // 0x1426cdb0f: mov rcx, rax
    rcx = v6152;

    // 0x1426cdb16: mov rsi, rax
    rsi = v6152;

    // 0x1426cdb2b: mov rax, qword ptr [rbp - 0x80]
    rax = v4694;

    // 0x1426cdb2f: mov r9, qword ptr [rbp - 0x88]
    r9 = v3923;

    // 0x1426cdb57: sete bl
    rbx = t87;

    // 0x1426cdb67: mov rdx, r8
    rdx = v6094;

    // 0x1426cdb6a: xor rdx, rax
    rdx = v6247;

    // 0x1426cdb71: mov rcx, rdx
    rcx = v6258;

    // 0x1426cdb78: mov rdi, rdx
    rdi = v6258;

    // 0x1426cdb8c: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4474;

    // 0x1426cdb93: mov r15, qword ptr [rbp - 0x70]
    r15 = v4078;

    // 0x1426cdbb7: mov rax, rcx
    rax = v6339;

    // 0x1426cdbc8: mov rdx, r8
    rdx = v6094;

    // 0x1426cdbcb: xor rdx, r10
    rdx = v6354;

    // 0x1426cdbd2: mov rcx, rdx
    rcx = v6365;

    // 0x1426cdbd9: mov rdi, rdx
    rdi = v6365;

    // 0x1426cdbed: mov r11, qword ptr [rbp - 0x58]
    r11 = v4657;

    // 0x1426cdbf1: mov r15, qword ptr [rbp - 0x128]
    r15 = v5027;

    // 0x1426cdc03: mov edx, ebx
    rdx = t88;

    // 0x1426cdc05: and dl, al
    rdx = t89;

    // 0x1426cdc07: and dl, r9b
    rdx = t89;

    // 0x1426cdc2e: xor r8, rax
    r8 = v6474;

    // 0x1426cdc35: mov rcx, r8
    rcx = v6483;

    // 0x1426cdc3c: mov r9, r8
    r9 = v6483;

    // 0x1426cdc50: add r9, qword ptr [rbp - 0xf0]
    r9 = v6523;

    // 0x1426cdc57: sub r9, qword ptr [rbp - 0xf8]
    r9 = v6530;

    // 0x1426cdc5e: sub r9, r14
    r9 = v6538;

    // 0x1426cdc61: sub r9, r13
    r9 = v6546;

    // 0x1426cdc64: sub r9, r12
    r9 = v6554;

    // 0x1426cdc74: mov rax, qword ptr [rbp - 0x120]
    rax = v5225;

    // 0x1426cdc7b: add rax, qword ptr [rbp - 0xe0]
    rax = v2961;

    // 0x1426cdc82: add rax, qword ptr [rbp - 0x118]
    rax = v6582;

    // 0x1426cdc89: add rax, qword ptr [rbp - 0x100]
    rax = v6590;

    // 0x1426cdc90: add rax, r13
    rax = v6598;

    // 0x1426cdc93: add rax, r12
    rax = v6606;

    // 0x1426cdc96: mov rcx, rax
    rcx = v6614;

    // 0x1426cdcaf: add rax, rsi
    rax = v6626;

    // 0x1426cdcb2: mov r10, rax
    r10 = v6647;

    // 0x1426cdcb9: mov r14, qword ptr [rbp - 0x80]
    r14 = v4694;

    // 0x1426cdcc6: mov rax, qword ptr [rbp - 0x148]
    rax = v2974;

    // 0x1426cdccd: mov rdx, rax
    rdx = v6687;

    // 0x1426cdcd0: and rax, 0xffffffffffffff00
    rax = t90;

    // 0x1426cdcd6: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3134;

    // 0x1426cdcdd: sub rax, rdi
    rax = v6691;

    // 0x1426cdce3: add rax, rsi
    rax = t91;

    // 0x1426cdce6: sub rdx, rdi
    rdx = v6689;

    // 0x1426cdce9: mov r13, qword ptr [rbp - 0x40]
    r13 = v3391;

    // 0x1426cdced: or r13, qword ptr [rbp - 0x28]
    r13 = v6726;

    // 0x1426cdcf1: mov rsi, r13
    rsi = v6728;

    // 0x1426cdcf8: imul rsi, rdx
    rsi = v6718;

    // 0x1426cdcfc: sub rax, rsi
    rax = t92;

    // 0x1426cdcff: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5541;

    // 0x1426cdd07: add rax, rsi
    rax = v6748;

    // 0x1426cdd0a: sub rdx, rax
    rdx = t93;

    // 0x1426cdd0d: mov r8, rax
    r8 = v6766;

    // 0x1426cdd10: mov r11, qword ptr [rbp - 0x150]
    r11 = v3052;

    // 0x1426cdd17: mov rax, rdi
    rax = v6698;

    // 0x1426cdd1a: sub r11, rdi
    r11 = v6784;

    // 0x1426cdd1d: mov rdi, r11
    rdi = v6788;

    // 0x1426cdd20: sub rdi, r8
    rdi = t94;

    // 0x1426cdd23: add r8, rax
    r8 = v6782;

    // 0x1426cdd26: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6031;

    // 0x1426cdd2a: or rsi, qword ptr [rbp - 0x18]
    rsi = v5955;

    // 0x1426cdd2e: mov r9, rdx
    r9 = v6774;

    // 0x1426cdd35: add r8, r9
    r8 = v6806;

    // 0x1426cdd38: sub rdi, r9
    rdi = v6798;

    // 0x1426cdd3b: sub rdx, r9
    rdx = v6774;

    // 0x1426cdd3e: mov r15, qword ptr [rbp - 0x108]
    r15 = v6207;

    // 0x1426cdd49: add r8, rdi
    r8 = v6829;

    // 0x1426cdd4c: sub rdx, rdi
    rdx = v6845;

    // 0x1426cdd53: add rdx, r8
    rdx = v6859;

    // 0x1426cdd56: mov rax, qword ptr [rbp - 0xb0]
    rax = v2673;

    // 0x1426cdd64: mov rax, qword ptr [rbp - 0x160]
    rax = v2987;

    // 0x1426cdd6b: sub rax, qword ptr [rbp - 0x140]
    rax = t95;

    // 0x1426cdd7c: add rax, rdx
    rax = t96;

    // 0x1426cdd7f: mov rdx, r13
    rdx = v6728;

    // 0x1426cdd82: imul rdx, rax
    rdx = v6923;

    // 0x1426cdd86: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3189;

    // 0x1426cdd8d: sub rdi, rdx
    rdi = t97;

    // 0x1426cdd94: mov r9, rbx
    r9 = v6760;

    // 0x1426cdd97: sub rax, rdx
    rax = t98;

    // 0x1426cdd9a: sub rax, rdi
    rax = v6953;

    // 0x1426cdd9d: add rdx, qword ptr [rbp - 0xc0]
    rdx = t99;

    // 0x1426cdda4: add rdx, rdi
    rdx = v6969;

    // 0x1426cddb5: or rbx, rsi
    rbx = v6998;

    // 0x1426cddb8: mov r10, qword ptr [rbp - 0x10]
    r10 = v2794;

    // 0x1426cddbc: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4474;

    // 0x1426cddc3: sub r10, rdi
    r10 = t100;

    // 0x1426cddc6: mov r14, rbx
    r14 = v7005;

    // 0x1426cddc9: imul rbx, r10
    rbx = v7016;

    // 0x1426cddcd: mov r12, qword ptr [rbp - 0x110]
    r12 = v4915;

    // 0x1426cddd4: sub r12, rdi
    r12 = t101;

    // 0x1426cddd7: sub r12, rbx
    r12 = t102;

    // 0x1426cddda: mov r13, r15
    r13 = v6853;

    // 0x1426cdde1: mov r15, r12
    r15 = v7050;

    // 0x1426cdde4: mov r8, r9
    r8 = v6951;

    // 0x1426cdde7: or r8, qword ptr [rbp - 0x98]
    r8 = v2866;

    // 0x1426cddee: or r8, r13
    r8 = v7048;

    // 0x1426cddf1: or r13, rcx
    r13 = v6636;

    // 0x1426cddf4: or r8, rcx
    r8 = v6636;

    // 0x1426cddf7: or r8, rsi
    r8 = v6816;

    // 0x1426cddfa: or rsi, r13
    rsi = v7072;

    // 0x1426cde05: add rdx, rax
    rdx = v6977;

    // 0x1426cde08: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1426cde14: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3000;

    // 0x1426cde1b: mov rax, qword ptr [rbp - 0x180]
    rax = v3039;

    // 0x1426cde22: sub rax, rdx
    rax = t103;

    // 0x1426cde25: or r14, r13
    r14 = v7024;

    // 0x1426cde28: imul r14, rax
    r14 = v7140;

    // 0x1426cde2c: add r14, rdx
    r14 = t104;

    // 0x1426cde37: lea rdx, [rbx + rdi]
    rdx = t105;

    // 0x1426cde3b: sub r10, rbx
    r10 = t106;

    // 0x1426cde3e: add rdx, r15
    rdx = v7178;

    // 0x1426cde41: sub r10, r15
    r10 = v7180;

    // 0x1426cde48: add r10, rdx
    r10 = v7188;

    // 0x1426cde53: mov r9, qword ptr [rbp - 0x28]
    r9 = v5344;

    // 0x1426cde57: or r8, r9
    r8 = v7227;

    // 0x1426cde5e: add r11, qword ptr [rbp - 0x90]
    r11 = v3134;

    // 0x1426cde65: mov rax, qword ptr [rbp - 0x178]
    rax = v3159;

    // 0x1426cde6c: add rax, qword ptr [rbp - 0xd8]
    rax = t107;

    // 0x1426cde73: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3373;

    // 0x1426cde7a: or r8, rsi
    r8 = v7258;

    // 0x1426cde7d: imul r8, rax
    r8 = v7250;

    // 0x1426cde81: add r8, qword ptr [rbp - 0xc0]
    r8 = t108;

    // 0x1426cde88: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3104;

    // 0x1426cdea0: mov r14, qword ptr [rbp - 0x198]
    r14 = v3091;

    // 0x1426cdec8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3923;

    // 0x1426cded4: mov r15, qword ptr [rbp - 0x60]
    r15 = v6339;

    // 0x1426cdedb: mov al, byte ptr [rbp - 2]
    rax = t56;

    // 0x1426cdede: and al, byte ptr [rbp - 0x50]
    rax = t109;

    // 0x1426cdee1: and al, byte ptr [rbp - 3]
    rax = t110;

    // 0x1426cdee4: mov r11d, eax
    r11 = t111;

    // 0x1426cdee7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4694;

    // 0x1426cdef2: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2901;

    // 0x1426cdef8: mov r10, rdi
    r10 = v7398;

    // 0x1426cdefb: movzx edi, r11b
    rdi = t112;

    // 0x1426cdf16: or rax, rdi
    rax = v7411;

    // 0x1426cdf19: or rax, r15
    rax = v7352;

    // 0x1426cdf1c: or rax, rbx
    rax = v7425;

    // 0x1426cdf1f: or rax, r9
    rax = v7227;

    // 0x1426cdf22: or rax, rsi
    rax = v7258;

    // 0x1426cdf2c: add rdx, r14
    rdx = v7481;

    // 0x1426cdf2f: add rax, qword ptr [rbp - 0xd0]
    rax = v3515;

    // 0x1426cdf5f: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3013;

    // 0x1426cdf66: and rax, r10
    rax = t113;

    // 0x1426cdf69: add rax, rax
    rax = t114;

    // 0x1426cdf76: lea rdi, [r10 + rdx]
    rdi = t115;

    // 0x1426cdf7a: mov r8, rdi
    r8 = v7568;

    // 0x1426cdf7d: sub rdi, rax
    rdi = t116;

    // 0x1426cdf8a: and r8, rbx
    r8 = t117;

    // 0x1426cdf8d: mov rax, r10
    rax = v7549;

    // 0x1426cdf90: shr rax, 0x2a
    rax = t118;

    // 0x1426cdf94: shr r10, 0x29
    r10 = t119;

    // 0x1426cdf98: and r10d, 0x18d05
    r10 = t120;

    // 0x1426cdfa2: adc eax, 0
    rax = t121;

    // 0x1426cdfa5: and rdi, rbx
    rdi = t122;

    // 0x1426cdfab: sbb eax, r10d
    rax = t123;

    // 0x1426cdfae: add eax, 0xc682
    rax = t124;

    // 0x1426cdfb3: shl rax, 0x2a
    rax = t125;

    // 0x1426cdfb7: or rax, rdi
    rax = t126;

    // 0x1426cdfba: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3117;

    // 0x1426cdfc1: sub rdx, rax
    rdx = t127;

    // 0x1426cdfc4: mov r8, qword ptr [rbp - 0x40]
    r8 = v6728;

    // 0x1426cdfc8: imul r8, rdx
    r8 = v7679;

    // 0x1426cdfcc: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v3065;

    // 0x1426cdfd3: sub rdi, rax
    rdi = t128;

    // 0x1426cdfd6: add rax, r8
    rax = t129;

    // 0x1426cdfd9: sub rdi, r8
    rdi = t130;

    // 0x1426cdfdc: sub rdx, r8
    rdx = t131;

    // 0x1426cdfdf: mov r14, qword ptr [rbp - 0x20]
    r14 = v5541;

    // 0x1426cdfe7: add rax, rdi
    rax = v7703;

    // 0x1426cdfea: sub rdx, rdi
    rdx = v7719;

    // 0x1426cdff2: add rdx, rax
    rdx = v7733;

    // 0x1426ce007: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2961;

    // 0x1426ce011: mov r10, qword ptr [rbp - 0x130]
    r10 = v5470;

    // 0x1426ce01c: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5828;

    // 0x1426ce020: sub rdi, rax
    rdi = v7790;

    // 0x1426ce02d: add rdx, rdi
    rdx = t132;

    // 0x1426ce030: mov r11, qword ptr [rbp - 0x18]
    r11 = v5955;

    // 0x1426ce038: add rax, rsi
    rax = v7774;

    // 0x1426ce03b: mov rdi, rsi
    rdi = v7774;

    // 0x1426ce03e: add rax, rdx
    rax = v7816;

    // 0x1426ce05b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6031;

    // 0x1426ce063: add rsi, rdx
    rsi = v7846;

    // 0x1426ce08d: add rdx, rax
    rdx = v7891;

    // 0x1426ce0aa: mov r8, qword ptr [rbp - 0x138]
    r8 = v5195;

    // 0x1426ce0cd: add rax, r8
    rax = v7946;

    // 0x1426ce0d4: sub r8, rax
    r8 = v7942;

    // 0x1426ce0e1: add rdx, r8
    rdx = v7968;

    // 0x1426ce0e8: sub r8, rdx
    r8 = v7960;

    // 0x1426ce0f5: add rsi, r8
    rsi = v7990;

    // 0x1426ce0fc: sub r8, rsi
    r8 = v7982;

    // 0x1426ce109: add rdi, r8
    rdi = v8012;

    // 0x1426ce110: sub r8, rdi
    r8 = v8004;

    // 0x1426ce113: mov r10, r8
    r10 = v8026;

    // 0x1426ce120: add r8, r10
    r8 = v8036;

    // 0x1426ce127: add r9, qword ptr [rbp - 0xe8]
    r9 = v3026;

    // 0x1426ce12e: add r9, rax
    r9 = v8050;

    // 0x1426ce131: add r9, rdx
    r9 = v8058;

    // 0x1426ce134: add r9, rsi
    r9 = v8066;

    // 0x1426ce137: add r9, rdi
    r9 = v8074;

    // 0x1426ce13a: add r9, r8
    r9 = v8082;

    // 0x1426ce155: pop rbp
    rbp = v2057;

    // 0x1406f4617: mov rbp, rsp
    rbp = v8129;

    // 0x1406f4621: mov rax, qword ptr [r12]
    rax = v6655;

    // 0x1406f462c: mov rax, qword ptr [r12 + 8]
    rax = v6879;

    // 0x1406f4635: mov rax, qword ptr [r12 + 0x30]
    rax = v7115;

    // 0x1406f4641: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7860;

    // 0x1406f467b: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1406f468d: mov rax, rdx
    rax = v8238;

    // 0x1406f46a9: imul rsi, r10
    rsi = v8258;

    // 0x1406f46b3: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1406f46bf: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1406f46ce: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1406f46da: mov rax, qword ptr [r12 + 0xe8]
    rax = v7159;

    // 0x1406f46e6: mov rax, qword ptr [r12 + 0xf0]
    rax = v7208;

    // 0x1406f46f5: mov r11, qword ptr [r12 + 0xf8]
    r11 = v7240;

    // 0x1406f4704: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1406f4713: mov rax, qword ptr [r12 + 0x120]
    rax = v7271;

    // 0x1406f471f: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x1406f472e: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1406f473a: mov rax, qword ptr [r12 + 0x170]
    rax = v7753;

    // 0x1406f4764: mov rdi, rdx
    rdi = v8238;

    // 0x1406f4777: imul r9, r10
    r9 = v8476;

    // 0x1406f479c: mov rdi, rdx
    rdi = v8238;

    // 0x1406f47af: imul r9, r10
    r9 = v8538;

    // 0x1406f47d4: mov rdi, rdx
    rdi = v8238;

    // 0x1406f47e7: imul r9, r10
    r9 = v8600;

    // 0x1406f480c: mov rdi, rdx
    rdi = v8238;

    // 0x1406f481f: imul r9, r10
    r9 = v8662;

    // 0x1406f4844: mov rdi, rdx
    rdi = v8238;

    // 0x1406f4857: imul r9, r10
    r9 = v8724;

    // 0x1406f487c: mov rdi, rdx
    rdi = v8238;

    // 0x1406f488f: imul r9, r10
    r9 = v8786;

    // 0x1406f48a3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8390;

    // 0x1406f48b8: mov rsi, rdx
    rsi = v8238;

    // 0x1406f48cb: imul rdi, r10
    rdi = v8850;

    // 0x1406f4933: imul rdx, r10
    rdx = v8970;

    // 0x1406f4948: mov rdi, rax
    rdi = v8995;

    // 0x1406f4966: mov rdx, rcx
    rdx = v9036;

    // 0x1406f4969: mov r8, qword ptr [rbp - 0x80]
    r8 = v8325;

    // 0x1406f4980: imul rsi, r10
    rsi = v9060;

    // 0x1406f4998: mov rax, rcx
    rax = v9036;

    // 0x1406f499b: mov r14, qword ptr [rbp - 0xc0]
    r14 = v8377;

    // 0x1406f49a2: sub rax, r14
    rax = t133;

    // 0x1406f49d4: mov rcx, rdx
    rcx = v9166;

    // 0x1406f49d7: imul rcx, rax
    rcx = v9105;

    // 0x1406f49fa: sub rax, r8
    rax = t134;

    // 0x1406f4a07: add rsi, rax
    rsi = t135;

    // 0x1406f4a0a: imul rsi, rdx
    rsi = v9217;

    // 0x1406f4a0e: add r8, r14
    r8 = t136;

    // 0x1406f4a11: add r8, rsi
    r8 = t137;

    // 0x1406f4a56: mov r10, qword ptr [rbp - 0xb0]
    r10 = v8351;

    // 0x1406f4a5d: mov r13, r10
    r13 = v9324;

    // 0x1406f4a60: and r13, rsi
    r13 = t138;

    // 0x1406f4a63: mov rcx, r10
    rcx = v9324;

    // 0x1406f4a66: shr rcx, 0x1b
    rcx = t139;

    // 0x1406f4a6a: and rcx, rsi
    rcx = t140;

    // 0x1406f4a74: imul r12, rcx, 0x4ee469d
    r12 = t141;

    // 0x1406f4a7b: mov rdi, r12
    rdi = v9362;

    // 0x1406f4a7e: shl rdi, 0x1b
    rdi = t142;

    // 0x1406f4a82: imul r9, r13, 0x1cb748f
    r9 = t143;

    // 0x1406f4a89: mov rsi, r9
    rsi = v9375;

    // 0x1406f4a8c: shl rsi, 0x1b
    rsi = t144;

    // 0x1406f4a90: imul r14, r13, 0x4ee469d
    r14 = t145;

    // 0x1406f4a97: add rsi, r14
    rsi = t146;

    // 0x1406f4a9a: mov r15, rsi
    r15 = v9392;

    // 0x1406f4a9d: add rsi, rdi
    rsi = t147;

    // 0x1406f4aaa: and r15, rdi
    r15 = t148;

    // 0x1406f4aad: and rdi, rsi
    rdi = t149;

    // 0x1406f4aba: and rax, rsi
    rax = t150;

    // 0x1406f4abd: add rax, rax
    rax = t151;

    // 0x1406f4aca: add rsi, r11
    rsi = t152;

    // 0x1406f4acd: mov r11, rsi
    r11 = v9445;

    // 0x1406f4ad0: sub rsi, rax
    rsi = t153;

    // 0x1406f4ad3: imul eax, r13d, 0x7fffe51
    rax = t154;

    // 0x1406f4ada: imul ecx, ecx, 0x1cb748f
    rcx = t155;

    // 0x1406f4ae0: add ecx, eax
    rcx = t156;

    // 0x1406f4ae2: shr r12, 0x1b
    r12 = t157;

    // 0x1406f4ae6: add r12d, ecx
    r12 = t158;

    // 0x1406f4ae9: shr r10, 0x36
    r10 = t159;

    // 0x1406f4aed: imul eax, r10d, 0x4ee469d
    rax = t160;

    // 0x1406f4af4: shr r9, 0x1b
    r9 = t161;

    // 0x1406f4af8: add r9d, eax
    r9 = t162;

    // 0x1406f4afb: add r9d, r12d
    r9 = t163;

    // 0x1406f4b08: and r11, r10
    r11 = t164;

    // 0x1406f4b0b: mov r12, rdi
    r12 = v9419;

    // 0x1406f4b0e: shr r12, 0x25
    r12 = t165;

    // 0x1406f4b17: seta al
    rax = t166;

    // 0x1406f4b1d: adc eax, r9d
    rax = t167;

    // 0x1406f4b2e: shr rdi, 0x24
    rdi = t168;

    // 0x1406f4b32: mov ecx, eax
    rcx = t167;

    // 0x1406f4b34: shl eax, 0x12
    rax = t169;

    // 0x1406f4b37: or edi, eax
    rdi = t170;

    // 0x1406f4b39: shl ecx, 0x11
    rcx = t171;

    // 0x1406f4b3c: and edi, 0x138ff51
    rdi = t172;

    // 0x1406f4b4f: adc r12d, ecx
    r12 = t173;

    // 0x1406f4b52: and rsi, r10
    rsi = t174;

    // 0x1406f4b58: sbb r12d, edi
    r12 = t175;

    // 0x1406f4b5b: add r12d, 0x49c7fa8
    r12 = t176;

    // 0x1406f4b62: shl r12, 0x25
    r12 = t177;

    // 0x1406f4b66: or r12, rsi
    r12 = t178;

    // 0x1406f4b7d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8325;

    // 0x1406f4b81: mov rax, rdi
    rax = v9723;

    // 0x1406f4b9e: mov r13, qword ptr [rbp - 0x48]
    r13 = v9144;

    // 0x1406f4ba2: imul rdx, r13
    rdx = v9747;

    // 0x1406f4bb9: mov rsi, rdx
    rsi = v9757;

    // 0x1406f4bfa: mov rax, r12
    rax = v9696;

    // 0x1406f4bfd: sub rax, r8
    rax = t179;

    // 0x1406f4c00: mov r15, qword ptr [rbp - 0x20]
    r15 = v9309;

    // 0x1406f4c13: mov rax, r8
    rax = v9727;

    // 0x1406f4c20: imul rdx, r13
    rdx = v9828;

    // 0x1406f4c3b: mov r12, rax
    r12 = v9936;

    // 0x1406f4c68: mov r11, qword ptr [rbp - 0x28]
    r11 = v8232;

    // 0x1406f4c6c: imul r8, r11
    r8 = v9974;

    // 0x1406f4c90: imul rcx, r13
    rcx = v10015;

    // 0x1406f4cbf: add r8, rdx
    r8 = v10070;

    // 0x1406f4cf6: imul rax, r11
    rax = v10137;

    // 0x1406f4d1a: imul rsi, r13
    rsi = v10176;

    // 0x1406f4d51: mov r9, rcx
    r9 = v10241;

    // 0x1406f4d5e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v8177;

    // 0x1406f4d65: mov rsi, r8
    rsi = v10253;

    // 0x1406f4d68: xor rsi, rax
    rsi = t180;

    // 0x1406f4d6b: imul rsi, rax
    rsi = t181;

    // 0x1406f4d6f: mov rcx, rsi
    rcx = v10264;

    // 0x1406f4d72: shr rcx, 0x3c
    rcx = t182;

    // 0x1406f4d76: mov rdi, rsi
    rdi = v10264;

    // 0x1406f4d79: shr rdi, 0x20
    rdi = t183;

    // 0x1406f4d7d: shr rdi, cl
    rdi = t184;

    // 0x1406f4d84: add r9, rdx
    r9 = v10249;

    // 0x1406f4d8b: xor rdi, rsi
    rdi = t185;

    // 0x1406f4d8e: imul rdi, rax
    rdi = t186;

    // 0x1406f4d9c: mov rdx, r8
    rdx = v10253;

    // 0x1406f4d9f: mov r14, r8
    r14 = v10253;

    // 0x1406f4da2: xor rdx, rax
    rdx = t187;

    // 0x1406f4da5: imul rdx, rax
    rdx = t188;

    // 0x1406f4da9: mov rcx, rdx
    rcx = v10340;

    // 0x1406f4dac: shr rcx, 0x3c
    rcx = t189;

    // 0x1406f4db0: mov r10, rdx
    r10 = v10340;

    // 0x1406f4db3: shr r10, 0x20
    r10 = t190;

    // 0x1406f4db7: shr r10, cl
    r10 = t191;

    // 0x1406f4dc4: xor r8, rsi
    r8 = t192;

    // 0x1406f4dc7: imul r8, rsi
    r8 = t193;

    // 0x1406f4dcb: mov rcx, r8
    rcx = v10378;

    // 0x1406f4dce: shr rcx, 0x3c
    rcx = t194;

    // 0x1406f4dd2: mov r9, r8
    r9 = v10378;

    // 0x1406f4dd5: shr r9, 0x20
    r9 = t195;

    // 0x1406f4dd9: shr r9, cl
    r9 = t196;

    // 0x1406f4ddc: xor r10, rdx
    r10 = t197;

    // 0x1406f4ddf: imul r10, rax
    r10 = t198;

    // 0x1406f4de3: xor r9, r8
    r9 = t199;

    // 0x1406f4de6: imul r9, rsi
    r9 = t200;

    // 0x1406f4dea: xor r9, rdi
    r9 = t201;

    // 0x1406f4df7: xor rax, r9
    rax = t202;

    // 0x1406f4e04: mov rsi, r14
    rsi = v10331;

    // 0x1406f4e07: xor rsi, rdx
    rsi = t203;

    // 0x1406f4e0a: imul rsi, rdx
    rsi = t204;

    // 0x1406f4e0e: mov rcx, rsi
    rcx = v10456;

    // 0x1406f4e11: shr rcx, 0x3c
    rcx = t205;

    // 0x1406f4e15: mov r8, rsi
    r8 = v10456;

    // 0x1406f4e18: shr r8, 0x20
    r8 = t206;

    // 0x1406f4e1c: shr r8, cl
    r8 = t207;

    // 0x1406f4e1f: xor r8, rsi
    r8 = t208;

    // 0x1406f4e22: imul r8, rdx
    r8 = t209;

    // 0x1406f4e26: xor r8, rdi
    r8 = t210;

    // 0x1406f4e33: xor rcx, r8
    rcx = t211;

    // 0x1406f4e36: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9790;

    // 0x1406f4e4a: xor r10, rdi
    r10 = t212;

    // 0x1406f4e5e: add rdx, r10
    rdx = t213;

    // 0x1406f4e63: or rcx, rax
    rcx = t214;

    // 0x1406f4e66: sete sil
    rsi = t215;

    // 0x1406f4e74: mov r8, r14
    r8 = v10331;

    // 0x1406f4e77: xor r8, rax
    r8 = t216;

    // 0x1406f4e7a: imul r8, rax
    r8 = t217;

    // 0x1406f4e7e: mov rcx, r8
    rcx = v10599;

    // 0x1406f4e81: shr rcx, 0x3c
    rcx = t218;

    // 0x1406f4e85: mov r9, r8
    r9 = v10599;

    // 0x1406f4e88: shr r9, 0x20
    r9 = t219;

    // 0x1406f4e8c: shr r9, cl
    r9 = t220;

    // 0x1406f4e8f: xor r9, r8
    r9 = t221;

    // 0x1406f4e92: imul r9, rax
    r9 = t222;

    // 0x1406f4e96: xor r9, rdi
    r9 = t223;

    // 0x1406f4ea8: sete cl
    rcx = t224;

    // 0x1406f4eab: mov r10, rcx
    r10 = v10663;

    // 0x1406f4eb8: mov r9, qword ptr [rbp - 0x98]
    r9 = v8312;

    // 0x1406f4ebf: mov r8, r9
    r8 = v10669;

    // 0x1406f4ec2: xor r8, rdi
    r8 = t225;

    // 0x1406f4ec5: imul r8, rdi
    r8 = t226;

    // 0x1406f4ec9: mov rcx, r8
    rcx = v10680;

    // 0x1406f4ecc: shr rcx, 0x3c
    rcx = t227;

    // 0x1406f4ed0: mov rax, r8
    rax = v10680;

    // 0x1406f4ed3: shr rax, 0x20
    rax = t228;

    // 0x1406f4ed7: shr rax, cl
    rax = t229;

    // 0x1406f4eda: and r10d, esi
    r10 = t230;

    // 0x1406f4ee1: xor rax, r8
    rax = t231;

    // 0x1406f4ee4: imul rax, rdi
    rax = t232;

    // 0x1406f4ef2: mov r8, r9
    r8 = v10669;

    // 0x1406f4ef5: mov r14, r9
    r14 = v10669;

    // 0x1406f4ef8: xor r8, rsi
    r8 = t233;

    // 0x1406f4efb: imul r8, rsi
    r8 = t234;

    // 0x1406f4eff: mov rcx, r8
    rcx = v10752;

    // 0x1406f4f02: shr rcx, 0x3c
    rcx = t235;

    // 0x1406f4f06: mov rdi, r8
    rdi = v10752;

    // 0x1406f4f09: shr rdi, 0x20
    rdi = t236;

    // 0x1406f4f0d: shr rdi, cl
    rdi = t237;

    // 0x1406f4f10: xor rdi, r8
    rdi = t238;

    // 0x1406f4f13: imul rdi, rsi
    rdi = t239;

    // 0x1406f4f17: xor rax, rdi
    rax = t240;

    // 0x1406f4f24: xor rsi, rax
    rsi = t241;

    // 0x1406f4f31: xor r9, r8
    r9 = t242;

    // 0x1406f4f34: imul r9, r8
    r9 = t243;

    // 0x1406f4f38: mov rcx, r9
    rcx = v10817;

    // 0x1406f4f3b: shr rcx, 0x3c
    rcx = t244;

    // 0x1406f4f3f: mov rax, r9
    rax = v10817;

    // 0x1406f4f42: shr rax, 0x20
    rax = t245;

    // 0x1406f4f46: shr rax, cl
    rax = t246;

    // 0x1406f4f49: xor rax, r9
    rax = t247;

    // 0x1406f4f4c: imul rax, r8
    rax = t248;

    // 0x1406f4f50: xor rax, rdi
    rax = t249;

    // 0x1406f4f5d: mov r9, r14
    r9 = v10743;

    // 0x1406f4f60: mov r12, r14
    r12 = v10743;

    // 0x1406f4f63: xor r9, r8
    r9 = t250;

    // 0x1406f4f66: imul r9, r8
    r9 = t251;

    // 0x1406f4f6a: mov rcx, r9
    rcx = v10877;

    // 0x1406f4f6d: shr rcx, 0x3c
    rcx = t252;

    // 0x1406f4f71: mov r14, r9
    r14 = v10877;

    // 0x1406f4f74: shr r14, 0x20
    r14 = t253;

    // 0x1406f4f78: shr r14, cl
    r14 = t254;

    // 0x1406f4f85: xor rcx, rax
    rcx = t255;

    // 0x1406f4f88: or rcx, rsi
    rcx = t256;

    // 0x1406f4f8b: xor r14, r9
    r14 = t257;

    // 0x1406f4f8e: imul r14, r8
    r14 = t258;

    // 0x1406f4f92: xor r14, rdi
    r14 = t259;

    // 0x1406f4f9f: xor rax, r14
    rax = t260;

    // 0x1406f4fa2: imul rdx, r10
    rdx = t261;

    // 0x1406f4fa9: mov r10, r11
    r10 = v9982;

    // 0x1406f4fbd: sub rsi, rdx
    rsi = t262;

    // 0x1406f4fc0: imul rsi, r8
    rsi = v10977;

    // 0x1406f4fc7: or rax, rcx
    rax = t263;

    // 0x1406f4fca: sete r8b
    r8 = t264;

    // 0x1406f4fce: mov r14, r8
    r14 = v11003;

    // 0x1406f4fdb: mov r8, r12
    r8 = v10868;

    // 0x1406f4fde: xor r8, rax
    r8 = t265;

    // 0x1406f4fe1: imul r8, rax
    r8 = t266;

    // 0x1406f4fe5: mov rcx, r8
    rcx = v11018;

    // 0x1406f4fe8: shr rcx, 0x3c
    rcx = t267;

    // 0x1406f4fec: mov r9, r8
    r9 = v11018;

    // 0x1406f4fef: shr r9, 0x20
    r9 = t268;

    // 0x1406f4ff3: shr r9, cl
    r9 = t269;

    // 0x1406f4ff6: and r14d, r10d
    r14 = t270;

    // 0x1406f5000: xor r9, r8
    r9 = t271;

    // 0x1406f5003: imul r9, rax
    r9 = t272;

    // 0x1406f5007: xor r9, rdi
    r9 = t273;

    // 0x1406f5011: add rsi, rdx
    rsi = t274;

    // 0x1406f5014: mov rax, r9
    rax = v11077;

    // 0x1406f5017: sub rax, rsi
    rax = t275;

    // 0x1406f5024: add r12, rax
    r12 = t276;

    // 0x1406f5027: imul r12, r14
    r12 = t277;

    // 0x1406f502b: add r12, rsi
    r12 = t278;

    // 0x1406f5038: mov r9, qword ptr [rbp - 0x18]
    r9 = v8266;

    // 0x1406f503c: mov rax, r9
    rax = v11137;

    // 0x1406f5046: mov rcx, rax
    rcx = v11148;

    // 0x1406f504d: mov rdx, rax
    rdx = v11148;

    // 0x1406f5064: mov r8, r9
    r8 = v11137;

    // 0x1406f506e: mov rcx, r8
    rcx = v11195;

    // 0x1406f5075: mov rax, r8
    rax = v11195;

    // 0x1406f5097: mov rdi, r9
    rdi = v11137;

    // 0x1406f50a1: mov rcx, rdi
    rcx = v11257;

    // 0x1406f50a8: mov r8, rdi
    r8 = v11257;

    // 0x1406f50e3: mov rdi, r9
    rdi = v11137;

    // 0x1406f50ed: mov rcx, rdi
    rcx = v11340;

    // 0x1406f50f4: mov r8, rdi
    r8 = v11340;

    // 0x1406f5121: mov rdi, rbx
    rdi = v8190;

    // 0x1406f5138: sub r11, r12
    r11 = t279;

    // 0x1406f5143: imul r11, rsi
    r11 = v11433;

    // 0x1406f5159: mov rsi, r9
    rsi = v11137;

    // 0x1406f5163: mov rcx, rsi
    rcx = v11485;

    // 0x1406f516a: mov r8, rsi
    r8 = v11485;

    // 0x1406f5181: sub r8, r12
    r8 = t280;

    // 0x1406f5184: sub r8, r11
    r8 = t281;

    // 0x1406f5191: add r9, r8
    r9 = t282;

    // 0x1406f519e: mov rax, qword ptr [rbp - 0x78]
    rax = v8416;

    // 0x1406f51a2: mov r10, rax
    r10 = v11567;

    // 0x1406f51a5: xor r10, rsi
    r10 = t283;

    // 0x1406f51a8: imul r10, rsi
    r10 = t284;

    // 0x1406f51ac: mov rcx, r10
    rcx = v11578;

    // 0x1406f51af: shr rcx, 0x3c
    rcx = t285;

    // 0x1406f51b3: mov rdx, r10
    rdx = v11578;

    // 0x1406f51b6: shr rdx, 0x20
    rdx = t286;

    // 0x1406f51ba: shr rdx, cl
    rdx = t287;

    // 0x1406f51c7: mov r14, rax
    r14 = v11567;

    // 0x1406f51ca: mov r13, rax
    r13 = v11567;

    // 0x1406f51cd: xor r14, r8
    r14 = t288;

    // 0x1406f51d0: imul r14, r8
    r14 = t289;

    // 0x1406f51d4: mov rcx, r14
    rcx = v11620;

    // 0x1406f51d7: shr rcx, 0x3c
    rcx = t290;

    // 0x1406f51db: mov rax, r14
    rax = v11620;

    // 0x1406f51de: shr rax, 0x20
    rax = t291;

    // 0x1406f51e2: shr rax, cl
    rax = t292;

    // 0x1406f51e5: xor rdx, r10
    rdx = t293;

    // 0x1406f51e8: imul rdx, rsi
    rdx = t294;

    // 0x1406f51ec: xor rax, r14
    rax = t295;

    // 0x1406f51ef: imul rax, r8
    rax = t296;

    // 0x1406f51f3: xor rdx, rax
    rdx = t297;

    // 0x1406f5200: xor rsi, rdx
    rsi = t298;

    // 0x1406f520d: mov r14, r13
    r14 = v11611;

    // 0x1406f5210: mov r8, r13
    r8 = v11611;

    // 0x1406f5213: xor r8, rdx
    r8 = t299;

    // 0x1406f5216: imul r8, rdx
    r8 = t300;

    // 0x1406f521a: mov rcx, r8
    rcx = v11700;

    // 0x1406f521d: shr rcx, 0x3c
    rcx = t301;

    // 0x1406f5221: mov r10, r8
    r10 = v11700;

    // 0x1406f5224: shr r10, 0x20
    r10 = t302;

    // 0x1406f5228: shr r10, cl
    r10 = t303;

    // 0x1406f522b: xor r10, r8
    r10 = t304;

    // 0x1406f522e: imul r10, rdx
    r10 = t305;

    // 0x1406f5232: xor r10, rax
    r10 = t306;

    // 0x1406f523f: xor rcx, r10
    rcx = t307;

    // 0x1406f5249: mov r10, qword ptr [rbp - 0x20]
    r10 = v9309;

    // 0x1406f5250: lea r13, [r11 + r9]
    r13 = v11454;

    // 0x1406f5254: add r13, r12
    r13 = t308;

    // 0x1406f5261: sub rdx, r13
    rdx = t309;

    // 0x1406f5270: or rcx, rsi
    rcx = t310;

    // 0x1406f5273: sete r8b
    r8 = t311;

    // 0x1406f5284: mov r10, r14
    r10 = v11689;

    // 0x1406f5287: mov rdi, r14
    rdi = v11689;

    // 0x1406f528a: xor r10, rsi
    r10 = t312;

    // 0x1406f528d: imul r10, rsi
    r10 = t313;

    // 0x1406f5291: mov rcx, r10
    rcx = v11837;

    // 0x1406f5294: shr rcx, 0x3c
    rcx = t314;

    // 0x1406f5298: mov r14, r10
    r14 = v11837;

    // 0x1406f529b: shr r14, 0x20
    r14 = t315;

    // 0x1406f529f: shr r14, cl
    r14 = t316;

    // 0x1406f52a2: xor r14, r10
    r14 = t317;

    // 0x1406f52a5: imul r14, rsi
    r14 = t318;

    // 0x1406f52a9: xor r14, rax
    r14 = t319;

    // 0x1406f52b9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10514;

    // 0x1406f52bd: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v9884;

    // 0x1406f52c8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9907;

    // 0x1406f52cc: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10529;

    // 0x1406f52dd: sete sil
    rsi = t320;

    // 0x1406f52e7: mov r15, rsi
    r15 = v11923;

    // 0x1406f52f4: xor rdi, r8
    rdi = t321;

    // 0x1406f52f7: imul rdi, r8
    rdi = t322;

    // 0x1406f52fb: mov rcx, rdi
    rcx = v11941;

    // 0x1406f52fe: shr rcx, 0x3c
    rcx = t323;

    // 0x1406f5302: mov rsi, rdi
    rsi = v11941;

    // 0x1406f5305: shr rsi, 0x20
    rsi = t324;

    // 0x1406f5309: shr rsi, cl
    rsi = t325;

    // 0x1406f530c: xor rsi, rdi
    rsi = t326;

    // 0x1406f530f: imul rsi, r8
    rsi = t327;

    // 0x1406f5313: xor rsi, rax
    rsi = t328;

    // 0x1406f531a: mov rax, rsi
    rax = v11981;

    // 0x1406f531d: sub rax, r12
    rax = t329;

    // 0x1406f5320: sub rax, r11
    rax = t330;

    // 0x1406f5323: sub rax, r9
    rax = v12009;

    // 0x1406f5326: sub rax, rdx
    rax = v12017;

    // 0x1406f5333: add rcx, rax
    rcx = t331;

    // 0x1406f5336: add r13, qword ptr [rbp - 0xc8]
    r13 = t332;

    // 0x1406f533d: add r13, rdx
    r13 = v12043;

    // 0x1406f534a: add rax, r13
    rax = t333;

    // 0x1406f5351: mov r13, r15
    r13 = v11930;

    // 0x1406f5354: add rax, rcx
    rax = v12061;

    // 0x1406f535b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8338;

    // 0x1406f535f: lea rax, [rdi + 4]
    rax = t334;

    // 0x1406f536d: and rcx, rax
    rcx = t335;

    // 0x1406f5370: shr rdi, 0x24
    rdi = t336;

    // 0x1406f5378: adc edi, 0
    rdi = t337;

    // 0x1406f5385: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10297;

    // 0x1406f5389: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v10082;

    // 0x1406f5394: shl rdi, 0x24
    rdi = t338;

    // 0x1406f5398: or rdi, rcx
    rdi = t339;

    // 0x1406f539b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10957;

    // 0x1406f539f: or rdx, qword ptr [rbp - 0x38]
    rdx = t340;

    // 0x1406f53a3: mov r15, qword ptr [rbp - 0x48]
    r15 = v11791;

    // 0x1406f53a7: mov rax, r15
    rax = v12171;

    // 0x1406f53aa: mov r9, qword ptr [rbp - 0x28]
    r9 = v11441;

    // 0x1406f53ae: or rax, r9
    rax = v12175;

    // 0x1406f53b1: or rax, rdx
    rax = t341;

    // 0x1406f53b4: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11048;

    // 0x1406f53bb: mov r12, rcx
    r12 = v12191;

    // 0x1406f53be: or r12, rbx
    r12 = v12193;

    // 0x1406f53c1: or r12, rax
    r12 = t342;

    // 0x1406f53c4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8266;

    // 0x1406f53c8: mov rax, qword ptr [rbp - 0x70]
    rax = v8164;

    // 0x1406f53cc: sub rsi, rax
    rsi = t343;

    // 0x1406f53cf: or r12, r13
    r12 = v12202;

    // 0x1406f53d2: imul rsi, r12
    rsi = t344;

    // 0x1406f53d6: add rsi, rax
    rsi = t345;

    // 0x1406f53dd: sub rax, rdi
    rax = t346;

    // 0x1406f53e0: mov rsi, rdx
    rsi = v12164;

    // 0x1406f53e3: or rsi, rcx
    rsi = t347;

    // 0x1406f53e6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8190;

    // 0x1406f53f5: mov r8, r10
    r8 = v11898;

    // 0x1406f53fb: mov rcx, rsi
    rcx = v12261;

    // 0x1406f5402: imul rcx, rax
    rcx = t348;

    // 0x1406f5406: add rdi, rcx
    rdi = t349;

    // 0x1406f5409: sub r8, rdi
    r8 = t350;

    // 0x1406f540c: imul r8, r9
    r8 = v12321;

    // 0x1406f5410: add rcx, r8
    rcx = t351;

    // 0x1406f5413: sub rax, rcx
    rax = t352;

    // 0x1406f5416: mov r9, rax
    r9 = v12341;

    // 0x1406f5425: mov r11, r10
    r11 = v11898;

    // 0x1406f542b: add rdi, r9
    rdi = v12313;

    // 0x1406f542e: sub rax, r9
    rax = v12341;

    // 0x1406f5431: sub r11, rdi
    r11 = t353;

    // 0x1406f5434: sub r11, r8
    r11 = t354;

    // 0x1406f5437: add rdi, r8
    rdi = t355;

    // 0x1406f543e: sub rax, r11
    rax = v12389;

    // 0x1406f5441: add rdi, r11
    rdi = v12413;

    // 0x1406f544c: add rdi, rax
    rdi = v12433;

    // 0x1406f544f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v7123;

    // 0x1406f5456: mov rax, qword ptr [rbp - 0x20]
    rax = v12075;

    // 0x1406f546e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8177;

    // 0x1406f5475: mov r11, qword ptr [rbp - 0x98]
    r11 = v8312;

    // 0x1406f547c: sub r11, rcx
    r11 = t356;

    // 0x1406f5483: imul r11, r12
    r11 = t357;

    // 0x1406f5487: add r11, rcx
    r11 = t358;

    // 0x1406f548a: sub rcx, rax
    rcx = t359;

    // 0x1406f5497: lea r8, [rcx + rdi]
    r8 = t360;

    // 0x1406f549b: imul r8, rsi
    r8 = t361;

    // 0x1406f549f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v8403;

    // 0x1406f54a6: sub rdx, rax
    rdx = t362;

    // 0x1406f54a9: sub rdx, r8
    rdx = t363;

    // 0x1406f54ac: add rdx, rdi
    rdx = t364;

    // 0x1406f54af: mov r9, rdx
    r9 = v12568;

    // 0x1406f54b2: imul r9, qword ptr [rbp - 0x28]
    r9 = v12576;

    // 0x1406f54b7: sub rcx, r8
    rcx = t365;

    // 0x1406f54ba: sub rcx, r9
    rcx = t366;

    // 0x1406f54bd: add rcx, rdi
    rcx = t367;

    // 0x1406f54c0: add r8, rax
    r8 = t368;

    // 0x1406f54c3: sub rdx, r9
    rdx = t369;

    // 0x1406f54c6: add r8, r9
    r8 = t370;

    // 0x1406f54c9: mov rax, rcx
    rax = v12598;

    // 0x1406f54d0: sub rdx, rax
    rdx = v12614;

    // 0x1406f54d3: sub rcx, rax
    rcx = v12598;

    // 0x1406f54d6: add r8, rax
    r8 = v12622;

    // 0x1406f54dd: sub rcx, rdx
    rcx = v12644;

    // 0x1406f54e0: add r8, rdx
    r8 = v12652;

    // 0x1406f54ed: add rax, r8
    rax = t371;

    // 0x1406f54f4: add rax, rcx
    rax = v12682;

    // 0x1406f54fb: mov rax, qword ptr [rbp - 0x18]
    rax = v12232;

    // 0x1406f5503: mov rax, qword ptr [rbp - 0xb8]
    rax = v8429;

    // 0x1406f550a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v8299;

    // 0x1406f5511: sub rdx, rax
    rdx = t372;

    // 0x1406f5514: imul rdx, r12
    rdx = t373;

    // 0x1406f5518: add rdx, rax
    rdx = t374;

    // 0x1406f5526: mov r12, r14
    r12 = v12464;

    // 0x1406f5529: mov rax, r10
    rax = v11898;

    // 0x1406f552c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8416;

    // 0x1406f5530: or rax, rcx
    rax = v12776;

    // 0x1406f5533: lea rsi, [r10 + rcx]
    rsi = v12776;

    // 0x1406f5537: mov r11, rsi
    r11 = v12785;

    // 0x1406f553a: sub r11, rax
    r11 = t375;

    // 0x1406f5547: mov rdi, r10
    rdi = v11898;

    // 0x1406f554d: mov r8, rsi
    r8 = v12785;

    // 0x1406f5550: and r8, rax
    r8 = t376;

    // 0x1406f5553: mov r14, rcx
    r14 = v12776;

    // 0x1406f5556: shr r14, 0x26
    r14 = t377;

    // 0x1406f555a: mov r9, r10
    r9 = v11898;

    // 0x1406f5564: or r13d, r14d
    r13 = t378;

    // 0x1406f556a: adc r9d, r14d
    r9 = t379;

    // 0x1406f556d: and rax, r11
    rax = t380;

    // 0x1406f5573: sbb r9d, r13d
    r9 = t381;

    // 0x1406f5576: shl r9, 0x26
    r9 = t382;

    // 0x1406f557a: or r9, rax
    r9 = t383;

    // 0x1406f5587: mov r13, qword ptr [rbp - 0x40]
    r13 = v8338;

    // 0x1406f558b: sub r13, r9
    r13 = t384;

    // 0x1406f5598: or rax, rbx
    rax = v11514;

    // 0x1406f55a6: mov rdx, r13
    rdx = v12913;

    // 0x1406f55ad: mov r8, r10
    r8 = v11898;

    // 0x1406f55bd: and rsi, rdi
    rsi = t385;

    // 0x1406f55c4: mov rax, rcx
    rax = v12776;

    // 0x1406f55c7: shr rax, 0x25
    rax = t386;

    // 0x1406f55ce: or ecx, eax
    rcx = t387;

    // 0x1406f55d3: adc r10d, eax
    r10 = t388;

    // 0x1406f55d6: and r11, rdi
    r11 = t389;

    // 0x1406f55dc: sbb r10d, ecx
    r10 = t390;

    // 0x1406f55df: shl r10, 0x25
    r10 = t391;

    // 0x1406f55e3: or r10, r11
    r10 = t392;

    // 0x1406f55e6: sub r10, r9
    r10 = t393;

    // 0x1406f55e9: sub r10, rdx
    r10 = v13071;

    // 0x1406f55ec: sub r13, rdx
    r13 = v12913;

    // 0x1406f55ef: lea rax, [rdx + r9]
    rax = v12893;

    // 0x1406f55f7: add rax, r10
    rax = v13095;

    // 0x1406f55fa: sub r13, r10
    r13 = v13087;

    // 0x1406f5602: add r13, rax
    r13 = v13101;

    // 0x1406f5605: mov rdi, r12
    rdi = v12772;

    // 0x1406f5610: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8351;

    // 0x1406f5617: sub r11, qword ptr [rbp - 0x118]
    r11 = t394;

    // 0x1406f5628: add r11, rax
    r11 = t395;

    // 0x1406f562b: mov r13, qword ptr [rbp - 0x120]
    r13 = v8932;

    // 0x1406f5647: mov r8, qword ptr [rbp - 0x28]
    r8 = v11441;

    // 0x1406f564b: mov rcx, r8
    rcx = v13181;

    // 0x1406f564e: or rcx, rbx
    rcx = v13183;

    // 0x1406f5651: mov rbx, rcx
    rbx = v13185;

    // 0x1406f5658: mov r10, qword ptr [rbp - 0xb8]
    r10 = v8429;

    // 0x1406f565f: sub r10, rsi
    r10 = t396;

    // 0x1406f566c: lea rcx, [r10 + r12]
    rcx = t397;

    // 0x1406f5670: mov rdx, qword ptr [rbp - 0x70]
    rdx = v12261;

    // 0x1406f5674: imul rcx, rdx
    rcx = t398;

    // 0x1406f5678: or rdx, rbx
    rdx = t399;

    // 0x1406f567b: imul rdx, r11
    rdx = t400;

    // 0x1406f567f: mov rbx, r13
    rbx = v13164;

    // 0x1406f5682: sub rbx, rdx
    rbx = t401;

    // 0x1406f5685: add rbx, qword ptr [rbp - 0x100]
    rbx = t402;

    // 0x1406f568c: sub r11, rdx
    r11 = t403;

    // 0x1406f568f: add rdx, qword ptr [rbp - 0x138]
    rdx = t404;

    // 0x1406f569a: sub r11, rbx
    r11 = v13254;

    // 0x1406f569d: add rdx, rbx
    rdx = v13262;

    // 0x1406f56a0: mov rax, qword ptr [rbp - 0x10]
    rax = v12073;

    // 0x1406f56a8: add rdx, r11
    rdx = v13282;

    // 0x1406f56ab: mov rbx, rdi
    rbx = v13129;

    // 0x1406f56b5: mov r11, qword ptr [rbp - 0x130]
    r11 = v9279;

    // 0x1406f56bc: or r11, r14
    r11 = v13317;

    // 0x1406f56bf: mov rdx, qword ptr [rbp - 0x140]
    rdx = v8364;

    // 0x1406f56c6: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9869;

    // 0x1406f56d0: or r11, rax
    r11 = v13319;

    // 0x1406f56d3: imul r11, rdx
    r11 = v13330;

    // 0x1406f56e1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8377;

    // 0x1406f56e8: mov rax, qword ptr [rbp - 0x40]
    rax = v8338;

    // 0x1406f56ec: sub rdx, rax
    rdx = t405;

    // 0x1406f56ef: imul rdx, qword ptr [rbp - 0x60]
    rdx = t406;

    // 0x1406f56f4: add rdx, rax
    rdx = t407;

    // 0x1406f56fe: add rsi, rcx
    rsi = t408;

    // 0x1406f5705: mov rax, r10
    rax = v13207;

    // 0x1406f5708: sub rax, rcx
    rax = t409;

    // 0x1406f570b: mov r14, qword ptr [rbp - 0x58]
    r14 = v11904;

    // 0x1406f570f: sub r14, rsi
    r14 = t410;

    // 0x1406f5712: add r14, r12
    r14 = t411;

    // 0x1406f5715: imul r8, r14
    r8 = v13442;

    // 0x1406f5719: sub rax, r8
    rax = t412;

    // 0x1406f571c: mov r11, r8
    r11 = v13450;

    // 0x1406f571f: add rax, r12
    rax = t413;

    // 0x1406f572c: imul rdx, qword ptr [rbp - 0x38]
    rdx = t414;

    // 0x1406f573b: add rsi, rdx
    rsi = t415;

    // 0x1406f573e: imul rsi, qword ptr [rbp - 0x30]
    rsi = v13480;

    // 0x1406f5743: sub rdx, rsi
    rdx = t416;

    // 0x1406f5750: add rdi, rdx
    rdi = t417;

    // 0x1406f5753: mov r15, qword ptr [rbp - 0x90]
    r15 = v11048;

    // 0x1406f575a: imul rdi, r15
    rdi = t418;

    // 0x1406f575e: sub rdx, rdi
    rdx = t419;

    // 0x1406f576b: add r12, rdx
    r12 = t420;

    // 0x1406f576e: imul r12, qword ptr [rbp - 0x50]
    r12 = v13526;

    // 0x1406f5773: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v11514;

    // 0x1406f577e: sub r14, r8
    r14 = t421;

    // 0x1406f5781: sub r14, rcx
    r14 = v13544;

    // 0x1406f5784: mov r13, rcx
    r13 = v13540;

    // 0x1406f5787: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11791;

    // 0x1406f578f: sub rdx, r12
    rdx = t422;

    // 0x1406f579c: add r8, rdx
    r8 = t423;

    // 0x1406f57a3: mov rbx, qword ptr [rbp - 0x10]
    rbx = v12073;

    // 0x1406f57a7: or rcx, rbx
    rcx = v13590;

    // 0x1406f57aa: or rcx, qword ptr [rbp - 0x18]
    rcx = v12937;

    // 0x1406f57ae: mov r10, qword ptr [rbp - 0x78]
    r10 = v8416;

    // 0x1406f57b2: sub r10, r9
    r10 = t424;

    // 0x1406f57b9: add rcx, r9
    rcx = v12893;

    // 0x1406f57bc: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7123;

    // 0x1406f57ca: add r11, qword ptr [rbp - 0x40]
    r11 = t425;

    // 0x1406f57ce: mov rcx, rax
    rcx = v13464;

    // 0x1406f57d1: sub rcx, r13
    rcx = v13649;

    // 0x1406f57d4: add r11, r13
    r11 = v13641;

    // 0x1406f57d7: sub rcx, r14
    rcx = v13651;

    // 0x1406f57da: add r11, r14
    r11 = v13659;

    // 0x1406f57e7: add rax, r11
    rax = t426;

    // 0x1406f57ee: mov r11, rbx
    r11 = v13590;

    // 0x1406f57f1: add rax, rcx
    rax = v13685;

    // 0x1406f57fb: mov r13, r9
    r13 = v13628;

    // 0x1406f57fe: mov r10, qword ptr [rbp - 0xc8]
    r10 = v8151;

    // 0x1406f5805: mov rbx, qword ptr [rbp - 0x80]
    rbx = v8325;

    // 0x1406f5819: imul rcx, qword ptr [rbp - 0x30]
    rcx = v13734;

    // 0x1406f582b: imul rax, r15
    rax = t427;

    // 0x1406f582f: add rax, rcx
    rax = t428;

    // 0x1406f583c: sub rcx, rax
    rcx = t429;

    // 0x1406f5849: add r9, rax
    r9 = t430;

    // 0x1406f5850: add r9, rcx
    r9 = v13780;

    // 0x1406f585a: mov r9, qword ptr [rbp - 0xf8]
    r9 = v10544;

    // 0x1406f5861: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v11077;

    // 0x1406f5868: sub rcx, r9
    rcx = t431;

    // 0x1406f5875: add rax, rcx
    rax = t432;

    // 0x1406f5878: imul rax, r15
    rax = t433;

    // 0x1406f587c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11981;

    // 0x1406f5880: sub rcx, r9
    rcx = t434;

    // 0x1406f5883: sub rcx, rax
    rcx = t435;

    // 0x1406f5886: mov r14, rcx
    r14 = v13847;

    // 0x1406f5893: add rcx, r14
    rcx = t436;

    // 0x1406f5896: add r9, r10
    r9 = t437;

    // 0x1406f5899: add r9, rax
    r9 = t438;

    // 0x1406f58a6: add rax, r9
    rax = t439;

    // 0x1406f58ad: add rax, rcx
    rax = v13885;

    // 0x1406f58c1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10710;

    // 0x1406f58c5: imul rcx, rax
    rcx = t440;

    // 0x1406f58c9: sub rdx, r8
    rdx = v13568;

    // 0x1406f58cc: add rdx, rax
    rdx = t441;

    // 0x1406f58d3: add rcx, rbx
    rcx = t442;

    // 0x1406f58d6: add rcx, rsi
    rcx = t443;

    // 0x1406f58d9: add rcx, rdi
    rcx = t444;

    // 0x1406f58dc: add rcx, r12
    rcx = t445;

    // 0x1406f58df: add rcx, r8
    rcx = v13968;

    // 0x1406f58e2: add rcx, rdx
    rcx = v13976;

    // 0x1406f58ef: add rax, rcx
    rax = t446;

    // 0x1406f58f2: add rax, qword ptr [rbp - 0x20]
    rax = t447;

    // 0x1406f58f6: mov r12, r13
    r12 = v13718;

    // 0x1406f5900: pop rbp
    rbp = v8124;

    // 0x1403d924d: mov rsp, r12
    rsp = v14010;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12456;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12694;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12713;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12742;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12526;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13121;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13296;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13349;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13384;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7271;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13620;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13699;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14044;

    // 0x14014ff7b: mov rax, rcx
    rax = v14038;

    // 0x14014ff88: mov r10, rsi
    r10 = v14172;

    // 0x14014ff8b: imul r10, r8
    r10 = t448;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14180;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t449;

    // 0x14014ff96: mov rcx, r10
    rcx = v14180;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t450;

    // 0x14014ff9d: shr rbx, cl
    rbx = t451;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14094;

    // 0x14014ffa3: xor rbx, r10
    rbx = t452;

    // 0x14014ffa6: imul rbx, r8
    rbx = t453;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t454;

    // 0x14014ffad: shl rax, 0x30
    rax = t455;

    // 0x14014ffb1: or rax, r9
    rax = t456;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t457;

    // 0x14014ffc9: neg rcx
    rcx = t458;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t459;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t460;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t461;

    // 0x14014fff8: imul rdx, rbx
    rdx = t462;

    // 0x140150003: sub r9, rdx
    r9 = t463;

    // 0x140150006: mov rdx, rax
    rdx = v14236;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t464;
    *(uint8_t*)0x7fff001fee4e = t465;
    *(uint8_t*)0x7fff001fee4d = t466;
    *(uint8_t*)0x7fff001fee4c = t467;
    *(uint8_t*)0x7fff001fee4b = t468;
    *(uint8_t*)0x7fff001fee4a = t469;
    *(uint8_t*)0x7fff001fee49 = t470;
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
    *(uint8_t*)0x7fff001fee77 = t471;
    *(uint8_t*)0x7fff001fee76 = t472;
    *(uint8_t*)0x7fff001fee75 = t473;
    *(uint8_t*)0x7fff001fee74 = t474;
    *(uint8_t*)0x7fff001fee73 = t475;
    *(uint8_t*)0x7fff001fee72 = t476;
    *(uint8_t*)0x7fff001fee71 = t477;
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
    *(uint8_t*)0x7fff001fee97 = t478;
    *(uint8_t*)0x7fff001fee96 = t479;
    *(uint8_t*)0x7fff001fee95 = t480;
    *(uint8_t*)0x7fff001fee94 = t481;
    *(uint8_t*)0x7fff001fee93 = t482;
    *(uint8_t*)0x7fff001fee92 = t483;
    *(uint8_t*)0x7fff001fee91 = t484;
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
    *(uint8_t*)0x7fff001feecf = t485;
    *(uint8_t*)0x7fff001feece = t486;
    *(uint8_t*)0x7fff001feecd = t487;
    *(uint8_t*)0x7fff001feecc = t488;
    *(uint8_t*)0x7fff001feecb = t489;
    *(uint8_t*)0x7fff001feeca = t490;
    *(uint8_t*)0x7fff001feec9 = t491;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t492;
    *(uint8_t*)0x7fff001fee26 = t493;
    *(uint8_t*)0x7fff001fee25 = t494;
    *(uint8_t*)0x7fff001fee24 = t495;
    *(uint8_t*)0x7fff001fee23 = t496;
    *(uint8_t*)0x7fff001fee22 = t497;
    *(uint8_t*)0x7fff001fee21 = t498;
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
    *(uint8_t*)0x7fff001fef2f = t499;
    *(uint8_t*)0x7fff001fef2e = t500;
    *(uint8_t*)0x7fff001fef2d = t501;
    *(uint8_t*)0x7fff001fef2c = t502;
    *(uint8_t*)0x7fff001fef2b = t503;
    *(uint8_t*)0x7fff001fef2a = t504;
    *(uint8_t*)0x7fff001fef29 = t505;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t506;
    *(uint8_t*)0x7fff001fef3e = t507;
    *(uint8_t*)0x7fff001fef3d = t508;
    *(uint8_t*)0x7fff001fef3c = t509;
    *(uint8_t*)0x7fff001fef3b = t510;
    *(uint8_t*)0x7fff001fef3a = t511;
    *(uint8_t*)0x7fff001fef39 = t512;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t513;
    *(uint8_t*)0x7fff001fef46 = t514;
    *(uint8_t*)0x7fff001fef45 = t515;
    *(uint8_t*)0x7fff001fef44 = t516;
    *(uint8_t*)0x7fff001fef43 = t517;
    *(uint8_t*)0x7fff001fef42 = t518;
    *(uint8_t*)0x7fff001fef41 = t519;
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
    *(uint8_t*)0x7fff001fef67 = t520;
    *(uint8_t*)0x7fff001fef66 = t521;
    *(uint8_t*)0x7fff001fef65 = t522;
    *(uint8_t*)0x7fff001fef64 = t523;
    *(uint8_t*)0x7fff001fef63 = t524;
    *(uint8_t*)0x7fff001fef62 = t525;
    *(uint8_t*)0x7fff001fef61 = t526;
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
    *(uint8_t*)0x7fff001fef97 = t527;
    *(uint8_t*)0x7fff001fef96 = t528;
    *(uint8_t*)0x7fff001fef95 = t529;
    *(uint8_t*)0x7fff001fef94 = t530;
    *(uint8_t*)0x7fff001fef93 = t531;
    *(uint8_t*)0x7fff001fef92 = t532;
    *(uint8_t*)0x7fff001fef91 = t533;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t534;
    *(uint8_t*)0x7fff001fef9e = t535;
    *(uint8_t*)0x7fff001fef9d = t536;
    *(uint8_t*)0x7fff001fef9c = t537;
    *(uint8_t*)0x7fff001fef9b = t538;
    *(uint8_t*)0x7fff001fef9a = t539;
    *(uint8_t*)0x7fff001fef99 = t540;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t541;
    *(uint8_t*)0x7fff001fefb6 = t542;
    *(uint8_t*)0x7fff001fefb5 = t543;
    *(uint8_t*)0x7fff001fefb4 = t544;
    *(uint8_t*)0x7fff001fefb3 = t545;
    *(uint8_t*)0x7fff001fefb2 = t546;
    *(uint8_t*)0x7fff001fefb1 = t547;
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

    // 0x1403f8972: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142728b12: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142728b23: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426cd03a: push rbp
    *(uint8_t*)0x7fff001fee37 = t520;
    *(uint8_t*)0x7fff001fee36 = t521;
    *(uint8_t*)0x7fff001fee35 = t522;
    *(uint8_t*)0x7fff001fee34 = t523;
    *(uint8_t*)0x7fff001fee33 = t524;
    *(uint8_t*)0x7fff001fee32 = t525;
    *(uint8_t*)0x7fff001fee31 = t526;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426cd055: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x1426cd092: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2831;

    // 0x1426cd0a7: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xde56894f9251c45f;

    // 0x1426cd0ba: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xde56894f9251c460;

    // 0x1426cd0eb: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v2961;

    // 0x1426cd0f7: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t548;
    *(uint8_t*)0x7fff001fecee = t549;
    *(uint8_t*)0x7fff001feced = t550;
    *(uint8_t*)0x7fff001fecec = t551;
    *(uint8_t*)0x7fff001feceb = t552;
    *(uint8_t*)0x7fff001fecea = t553;
    *(uint8_t*)0x7fff001fece9 = t554;
    *(uint64_t*)0x7fff001fece8 = v2974;

    // 0x1426cd103: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t555;
    *(uint8_t*)0x7fff001fecd6 = t556;
    *(uint8_t*)0x7fff001fecd5 = t557;
    *(uint8_t*)0x7fff001fecd4 = t558;
    *(uint8_t*)0x7fff001fecd3 = t559;
    *(uint8_t*)0x7fff001fecd2 = t560;
    *(uint8_t*)0x7fff001fecd1 = t561;
    *(uint64_t*)0x7fff001fecd0 = v2987;

    // 0x1426cd10f: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t562;
    *(uint8_t*)0x7fff001fecae = t563;
    *(uint8_t*)0x7fff001fecad = t564;
    *(uint8_t*)0x7fff001fecac = t565;
    *(uint8_t*)0x7fff001fecab = t566;
    *(uint8_t*)0x7fff001fecaa = t567;
    *(uint8_t*)0x7fff001feca9 = t568;
    *(uint64_t*)0x7fff001feca8 = v3000;

    // 0x1426cd11e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t569;
    *(uint8_t*)0x7fff001fed8e = t570;
    *(uint8_t*)0x7fff001fed8d = t571;
    *(uint8_t*)0x7fff001fed8c = t572;
    *(uint8_t*)0x7fff001fed8b = t573;
    *(uint8_t*)0x7fff001fed8a = t574;
    *(uint8_t*)0x7fff001fed89 = t575;
    *(uint64_t*)0x7fff001fed88 = v3013;

    // 0x1426cd12d: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v3026;

    // 0x1426cd13c: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t576;
    *(uint8_t*)0x7fff001fecb6 = t577;
    *(uint8_t*)0x7fff001fecb5 = t578;
    *(uint8_t*)0x7fff001fecb4 = t579;
    *(uint8_t*)0x7fff001fecb3 = t580;
    *(uint8_t*)0x7fff001fecb2 = t581;
    *(uint8_t*)0x7fff001fecb1 = t582;
    *(uint64_t*)0x7fff001fecb0 = v3039;

    // 0x1426cd14b: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t583;
    *(uint8_t*)0x7fff001fece6 = t584;
    *(uint8_t*)0x7fff001fece5 = t585;
    *(uint8_t*)0x7fff001fece4 = t586;
    *(uint8_t*)0x7fff001fece3 = t587;
    *(uint8_t*)0x7fff001fece2 = t588;
    *(uint8_t*)0x7fff001fece1 = t589;
    *(uint64_t*)0x7fff001fece0 = v3052;

    // 0x1426cd15a: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = t590;
    *(uint8_t*)0x7fff001fec8e = t591;
    *(uint8_t*)0x7fff001fec8d = t592;
    *(uint8_t*)0x7fff001fec8c = t593;
    *(uint8_t*)0x7fff001fec8b = t594;
    *(uint8_t*)0x7fff001fec8a = t595;
    *(uint8_t*)0x7fff001fec89 = t596;
    *(uint64_t*)0x7fff001fec88 = v3065;

    // 0x1426cd169: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t597;
    *(uint8_t*)0x7fff001fed5e = t598;
    *(uint8_t*)0x7fff001fed5d = t599;
    *(uint8_t*)0x7fff001fed5c = t600;
    *(uint8_t*)0x7fff001fed5b = t601;
    *(uint8_t*)0x7fff001fed5a = t602;
    *(uint8_t*)0x7fff001fed59 = t603;
    *(uint64_t*)0x7fff001fed58 = v3078;

    // 0x1426cd178: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3091;

    // 0x1426cd187: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3104;

    // 0x1426cd196: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t604;
    *(uint8_t*)0x7fff001fec96 = t605;
    *(uint8_t*)0x7fff001fec95 = t606;
    *(uint8_t*)0x7fff001fec94 = t607;
    *(uint8_t*)0x7fff001fec93 = t608;
    *(uint8_t*)0x7fff001fec92 = t609;
    *(uint8_t*)0x7fff001fec91 = t610;
    *(uint64_t*)0x7fff001fec90 = v3117;

    // 0x1426cd1d3: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2939;

    // 0x1426cd1d7: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0x80;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xe0;
    *(uint8_t*)0x7fff001fecb9 = 0xf;
    *(uint64_t*)0x7fff001fecb8 = v3159;

    // 0x1426cd1e1: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0xe0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xe0;
    *(uint8_t*)0x7fff001fecd9 = 0x13;
    *(uint64_t*)0x7fff001fecd8 = v3189;

    // 0x1426cd1e8: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3134;

    // 0x1426cd207: cmp r9, 0x50
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426cd219: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v2866;

    // 0x1426cd22d: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2901;

    // 0x1426cd23c: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3339;

    // 0x1426cd250: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3373;

    // 0x1426cd25a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3391;

    // 0x1426cd270: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3431;

    // 0x1426cd281: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3448;

    // 0x1426cd28b: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3467;

    // 0x1426cd29c: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0xd2;
    *(uint8_t*)0x7fff001fecce = 0x5f;
    *(uint8_t*)0x7fff001feccd = 0x53;
    *(uint8_t*)0x7fff001feccc = 0x3;
    *(uint8_t*)0x7fff001feccb = 0x24;
    *(uint8_t*)0x7fff001fecca = 0xb0;
    *(uint8_t*)0x7fff001fecc9 = 0x9b;
    *(uint64_t*)0x7fff001fecc8 = v3488;

    // 0x1426cd2b2: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v3515;

    // 0x1426cd2bd: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3534;

    // 0x1426cd343: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3553;

    // 0x1426cd36c: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3664;

    // 0x1426cd39f: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x1426cd3de: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426cd3e9: mov dword ptr [rbp - 0x9c], ecx
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x1426cd40c: cmp r14, r9
    *(bytes<0>*)<sym> = 0xb8c97aa22435c670;

    // 0x1426cd412: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3923;

    // 0x1426cd438: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3985;

    // 0x1426cd464: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3904;

    // 0x1426cd478: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4078;

    // 0x1426cd488: mov r11d, r10d
    *(bytes<0>*)<sym> = t611;

    // 0x1426cd48b: and r11d, ebx
    *(bytes<0>*)<sym> = t612;

    // 0x1426cd494: mov ecx, r10d
    *(bytes<0>*)<sym> = t611;

    // 0x1426cd497: and ecx, r15d
    *(bytes<0>*)<sym> = t613;

    // 0x1426cd49a: add ecx, ecx
    *(bytes<0>*)<sym> = t614;

    // 0x1426cd49c: add r15d, r10d
    *(bytes<0>*)<sym> = t615;

    // 0x1426cd49f: and r15d, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x1426cd4a2: neg ecx
    *(bytes<0>*)<sym> = t617;

    // 0x1426cd4a4: add ecx, r10d
    *(bytes<0>*)<sym> = t618;

    // 0x1426cd4a7: add ecx, 0x1a8a6c0
    *(bytes<0>*)<sym> = t619;

    // 0x1426cd4ad: and ecx, ebx
    *(bytes<0>*)<sym> = t620;

    // 0x1426cd4b6: mov edi, esi
    *(bytes<0>*)<sym> = t621;

    // 0x1426cd4b8: and edi, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x1426cd4c4: and r9d, 0x2446c7c
    *(bytes<0>*)<sym> = t623;

    // 0x1426cd4ce: cmp ecx, r15d
    *(bytes<0>*)<sym> = t624;

    // 0x1426cd4d5: cmp r15d, r11d
    *(bytes<0>*)<sym> = t625;

    // 0x1426cd4d8: adc esi, 0x122363e
    *(bytes<0>*)<sym> = t626;

    // 0x1426cd4e1: sub r11d, r9d
    *(bytes<0>*)<sym> = t627;

    // 0x1426cd4e4: sub r11d, r10d
    *(bytes<0>*)<sym> = t628;

    // 0x1426cd4f1: and r15d, ebx
    *(bytes<0>*)<sym> = t629;

    // 0x1426cd4f4: and esi, ebx
    *(bytes<0>*)<sym> = t630;

    // 0x1426cd507: and ebx, 0x6ec
    *(bytes<0>*)<sym> = t631;

    // 0x1426cd50d: or r9d, r10d
    *(bytes<0>*)<sym> = t632;

    // 0x1426cd510: neg r9d
    *(bytes<0>*)<sym> = t633;

    // 0x1426cd513: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1426cd51d: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t634;

    // 0x1426cd528: and r12d, r10d
    *(bytes<0>*)<sym> = t635;

    // 0x1426cd52e: cmp r15d, esi
    *(bytes<0>*)<sym> = t636;

    // 0x1426cd535: or r9d, r12d
    *(bytes<0>*)<sym> = t637;

    // 0x1426cd538: or r9d, ebx
    *(bytes<0>*)<sym> = t638;

    // 0x1426cd53b: cmp esi, edi
    *(bytes<0>*)<sym> = t639;

    // 0x1426cd542: sub r11d, r9d
    *(bytes<0>*)<sym> = t640;

    // 0x1426cd552: add r11d, 0xb76
    *(bytes<0>*)<sym> = t641;

    // 0x1426cd560: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t642;
    *(uint8_t*)0x7fff001fed7e = t643;
    *(uint8_t*)0x7fff001fed7d = t644;
    *(uint8_t*)0x7fff001fed7c = t645;
    *(uint8_t*)0x7fff001fed7b = t646;
    *(uint8_t*)0x7fff001fed7a = t647;
    *(uint8_t*)0x7fff001fed79 = t648;
    *(uint64_t*)0x7fff001fed78 = v4474;

    // 0x1426cd606: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4657;

    // 0x1426cd6c7: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426cd6d0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426cd6e2: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v4915;

    // 0x1426cd749: mov qword ptr [rbp - 0x128], r11
    *(uint64_t*)0x7fff001fed08 = v5027;

    // 0x1426cd7db: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v5195;

    // 0x1426cd7f9: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v5225;

    // 0x1426cd85d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa4cb20d90a82b170;

    // 0x1426cd86d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5344;

    // 0x1426cd8d6: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v5470;

    // 0x1426cd8e1: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v5488;

    // 0x1426cd8ec: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4694;

    // 0x1426cd906: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5541;

    // 0x1426cd91b: cmp r11, rcx
    *(bytes<0>*)<sym> = t649;

    // 0x1426cd935: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t650;
    *(uint8_t*)0x7fff001fee2e = t650;

    // 0x1426cd969: movups xmmword ptr [rcx + r9], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x1426cd982: cmp rdi, rcx
    *(bytes<0>*)<sym> = t651;

    // 0x1426cd988: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t652;
    *(uint8_t*)0x7fff001fee2d = t652;

    // 0x1426cd9c5: mov qword ptr [rcx + r10], r9
    *(uint8_t*)0x7fff001fec67 = t653;
    *(uint8_t*)0x7fff001fec66 = t654;
    *(uint8_t*)0x7fff001fec65 = t655;
    *(uint8_t*)0x7fff001fec64 = t656;
    *(uint8_t*)0x7fff001fec63 = t657;
    *(uint8_t*)0x7fff001fec62 = t658;
    *(uint8_t*)0x7fff001fec61 = t659;
    *(uint64_t*)0x7fff001fec60 = v5728;

    // 0x1426cd9dd: cmp rdi, rcx
    *(bytes<0>*)<sym> = t660;

    // 0x1426cda17: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t661;
    *(uint8_t*)0x7fff001fedbe = t662;
    *(uint8_t*)0x7fff001fedbd = t663;
    *(uint8_t*)0x7fff001fedbc = t664;
    *(uint8_t*)0x7fff001fedbb = t665;
    *(uint8_t*)0x7fff001fedba = t666;
    *(uint8_t*)0x7fff001fedb9 = t667;
    *(uint64_t*)0x7fff001fedb8 = v5828;

    // 0x1426cda60: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5917;

    // 0x1426cda6a: movzx eax, bl
    *(bytes<0>*)<sym> = t668;
    *(bytes<0>*)<sym> = t669;

    // 0x1426cda73: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5955;

    // 0x1426cda7b: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v5523;

    // 0x1426cda89: mov qword ptr [rbp - 0xf8], r13
    *(uint64_t*)0x7fff001fed38 = v5554;

    // 0x1426cdaa9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6031;

    // 0x1426cdab5: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v6053;

    // 0x1426cdb3c: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v6207;

    // 0x1426cdb54: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xaa7e2bf8f5768c14;

    // 0x1426cdb97: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001fec67 = t670;
    *(uint8_t*)0x7fff001fec66 = t671;
    *(uint8_t*)0x7fff001fec65 = t672;
    *(uint8_t*)0x7fff001fec64 = t673;
    *(uint8_t*)0x7fff001fec63 = t674;
    *(uint8_t*)0x7fff001fec62 = t675;
    *(uint8_t*)0x7fff001fec61 = t676;
    *(uint64_t*)0x7fff001fec60 = v6289;

    // 0x1426cdbb1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfe5241829529cd22;

    // 0x1426cdbba: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6339;

    // 0x1426cdbf8: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint8_t*)0x7fff001fec73 = 0x40;
    *(uint8_t*)0x7fff001fec72 = 0xb;
    *(uint8_t*)0x7fff001fec71 = 0xfb;
    *(uint64_t*)0x7fff001fec70 = v6398;

    // 0x1426cdc03: mov edx, ebx
    *(bytes<0>*)<sym> = t677;

    // 0x1426cdc19: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4ac4cfa753823ea9;

    // 0x1426cdc21: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1426cdcb5: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6647;

    // 0x1426cdcf4: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v6728;

    // 0x1426cdd5d: mov qword ptr [rax], r10
    *(uint64_t*)0x7fff001fee40 = v6655;

    // 0x1426cdd60: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t678;
    *(uint8_t*)0x7fff001fee4e = t679;
    *(uint8_t*)0x7fff001fee4d = t680;
    *(uint8_t*)0x7fff001fee4c = t681;
    *(uint8_t*)0x7fff001fee4b = t682;
    *(uint8_t*)0x7fff001fee4a = t683;
    *(uint8_t*)0x7fff001fee49 = t684;
    *(uint64_t*)0x7fff001fee48 = v6879;

    // 0x1426cddfd: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7093;

    // 0x1426cde0f: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t685;
    *(uint8_t*)0x7fff001fee76 = t686;
    *(uint8_t*)0x7fff001fee75 = t687;
    *(uint8_t*)0x7fff001fee74 = t688;
    *(uint8_t*)0x7fff001fee73 = t689;
    *(uint8_t*)0x7fff001fee72 = t690;
    *(uint8_t*)0x7fff001fee71 = t691;
    *(uint64_t*)0x7fff001fee70 = v7115;

    // 0x1426cde2f: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t692;
    *(uint8_t*)0x7fff001fef2e = t693;
    *(uint8_t*)0x7fff001fef2d = t694;
    *(uint8_t*)0x7fff001fef2c = t695;
    *(uint8_t*)0x7fff001fef2b = t696;
    *(uint8_t*)0x7fff001fef2a = t697;
    *(uint8_t*)0x7fff001fef29 = t698;
    *(uint64_t*)0x7fff001fef28 = v7159;

    // 0x1426cde4b: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t699;
    *(uint8_t*)0x7fff001fef36 = t700;
    *(uint8_t*)0x7fff001fef35 = t701;
    *(uint8_t*)0x7fff001fef34 = t702;
    *(uint8_t*)0x7fff001fef33 = t703;
    *(uint8_t*)0x7fff001fef32 = t704;
    *(uint8_t*)0x7fff001fef31 = t705;
    *(uint64_t*)0x7fff001fef30 = v7208;

    // 0x1426cdeba: mov qword ptr [r12 + 0xf8], r11
    *(uint64_t*)0x7fff001fef38 = v7240;

    // 0x1426cdee4: mov r11d, eax
    *(bytes<0>*)<sym> = t706;

    // 0x1426cdefb: movzx edi, r11b
    *(bytes<0>*)<sym> = t707;
    *(bytes<0>*)<sym> = t708;

    // 0x1426cdf3d: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t709;
    *(uint8_t*)0x7fff001fef66 = t710;
    *(uint8_t*)0x7fff001fef65 = t711;
    *(uint8_t*)0x7fff001fef64 = t712;
    *(uint8_t*)0x7fff001fef63 = t713;
    *(uint8_t*)0x7fff001fef62 = t714;
    *(uint8_t*)0x7fff001fef61 = t715;
    *(uint64_t*)0x7fff001fef60 = v7271;

    // 0x1426cdf45: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7506;

    // 0x1426cdf4d: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7498;

    // 0x1426cdf98: and r10d, 0x18d05
    *(bytes<0>*)<sym> = t716;

    // 0x1426cdf9f: cmp r8, rdx
    *(bytes<0>*)<sym> = t717;

    // 0x1426cdfa2: adc eax, 0
    *(bytes<0>*)<sym> = t718;

    // 0x1426cdfa8: cmp r8, rdi
    *(bytes<0>*)<sym> = t719;

    // 0x1426cdfab: sbb eax, r10d
    *(bytes<0>*)<sym> = t720;

    // 0x1426cdfae: add eax, 0xc682
    *(bytes<0>*)<sym> = t721;

    // 0x1426cdff5: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t722;
    *(uint8_t*)0x7fff001fefb6 = t723;
    *(uint8_t*)0x7fff001fefb5 = t724;
    *(uint8_t*)0x7fff001fefb4 = t725;
    *(uint8_t*)0x7fff001fefb3 = t726;
    *(uint8_t*)0x7fff001fefb2 = t727;
    *(uint8_t*)0x7fff001fefb1 = t728;
    *(uint64_t*)0x7fff001fefb0 = v7753;

    // 0x1426ce066: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7860;

    // 0x1426ce090: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7903;

    // 0x1406f4616: push rbp
    *(uint8_t*)0x7fff001fee37 = t729;
    *(uint8_t*)0x7fff001fee36 = t730;
    *(uint8_t*)0x7fff001fee35 = t731;
    *(uint8_t*)0x7fff001fee34 = t732;
    *(uint8_t*)0x7fff001fee33 = t733;
    *(uint8_t*)0x7fff001fee32 = t734;
    *(uint8_t*)0x7fff001fee31 = t735;
    *(uint64_t*)0x7fff001fee30 = v8124;

    // 0x1406f4625: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xb3;
    *(uint8_t*)0x7fff001fed6e = 0xd8;
    *(uint8_t*)0x7fff001fed6d = 0xb6;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x1;
    *(uint8_t*)0x7fff001fed6a = 0x86;
    *(uint8_t*)0x7fff001fed69 = 0x46;
    *(uint64_t*)0x7fff001fed68 = v8151;

    // 0x1406f4631: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t736;
    *(uint8_t*)0x7fff001fedc6 = t737;
    *(uint8_t*)0x7fff001fedc5 = t738;
    *(uint8_t*)0x7fff001fedc4 = t739;
    *(uint8_t*)0x7fff001fedc3 = t740;
    *(uint8_t*)0x7fff001fedc2 = t741;
    *(uint8_t*)0x7fff001fedc1 = t742;
    *(uint64_t*)0x7fff001fedc0 = v8164;

    // 0x1406f463a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t743;
    *(uint8_t*)0x7fff001fed96 = t744;
    *(uint8_t*)0x7fff001fed95 = t745;
    *(uint8_t*)0x7fff001fed94 = t746;
    *(uint8_t*)0x7fff001fed93 = t747;
    *(uint8_t*)0x7fff001fed92 = t748;
    *(uint8_t*)0x7fff001fed91 = t749;
    *(uint64_t*)0x7fff001fed90 = v8177;

    // 0x1406f4660: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x83c8a0b292170159;

    // 0x1406f4674: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x83c8a0b29217015a;

    // 0x1406f46a5: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v8266;

    // 0x1406f46b8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t750;
    *(uint8_t*)0x7fff001fed0e = t751;
    *(uint8_t*)0x7fff001fed0d = t752;
    *(uint8_t*)0x7fff001fed0c = t753;
    *(uint8_t*)0x7fff001fed0b = t754;
    *(uint8_t*)0x7fff001fed0a = t755;
    *(uint8_t*)0x7fff001fed09 = t756;
    *(uint64_t*)0x7fff001fed08 = v8299;

    // 0x1406f46c7: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t757;
    *(uint8_t*)0x7fff001fed9e = t758;
    *(uint8_t*)0x7fff001fed9d = t759;
    *(uint8_t*)0x7fff001fed9c = t760;
    *(uint8_t*)0x7fff001fed9b = t761;
    *(uint8_t*)0x7fff001fed9a = t762;
    *(uint8_t*)0x7fff001fed99 = t763;
    *(uint64_t*)0x7fff001fed98 = v8312;

    // 0x1406f46d6: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v8325;

    // 0x1406f46e2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t764;
    *(uint8_t*)0x7fff001fedf6 = t765;
    *(uint8_t*)0x7fff001fedf5 = t766;
    *(uint8_t*)0x7fff001fedf4 = t767;
    *(uint8_t*)0x7fff001fedf3 = t768;
    *(uint8_t*)0x7fff001fedf2 = t769;
    *(uint8_t*)0x7fff001fedf1 = t770;
    *(uint64_t*)0x7fff001fedf0 = v8338;

    // 0x1406f46ee: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t771;
    *(uint8_t*)0x7fff001fed86 = t772;
    *(uint8_t*)0x7fff001fed85 = t773;
    *(uint8_t*)0x7fff001fed84 = t774;
    *(uint8_t*)0x7fff001fed83 = t775;
    *(uint8_t*)0x7fff001fed82 = t776;
    *(uint8_t*)0x7fff001fed81 = t777;
    *(uint64_t*)0x7fff001fed80 = v8351;

    // 0x1406f46fd: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8364;

    // 0x1406f470c: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t778;
    *(uint8_t*)0x7fff001fed76 = t779;
    *(uint8_t*)0x7fff001fed75 = t780;
    *(uint8_t*)0x7fff001fed74 = t781;
    *(uint8_t*)0x7fff001fed73 = t782;
    *(uint8_t*)0x7fff001fed72 = t783;
    *(uint8_t*)0x7fff001fed71 = t784;
    *(uint64_t*)0x7fff001fed70 = v8377;

    // 0x1406f471b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t785;
    *(uint8_t*)0x7fff001fee06 = t786;
    *(uint8_t*)0x7fff001fee05 = t787;
    *(uint8_t*)0x7fff001fee04 = t788;
    *(uint8_t*)0x7fff001fee03 = t789;
    *(uint8_t*)0x7fff001fee02 = t790;
    *(uint8_t*)0x7fff001fee01 = t791;
    *(uint64_t*)0x7fff001fee00 = v8390;

    // 0x1406f4727: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t792;
    *(uint8_t*)0x7fff001fed26 = t793;
    *(uint8_t*)0x7fff001fed25 = t794;
    *(uint8_t*)0x7fff001fed24 = t795;
    *(uint8_t*)0x7fff001fed23 = t796;
    *(uint8_t*)0x7fff001fed22 = t797;
    *(uint8_t*)0x7fff001fed21 = t798;
    *(uint64_t*)0x7fff001fed20 = v8403;

    // 0x1406f4736: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t799;
    *(uint8_t*)0x7fff001fedbe = t800;
    *(uint8_t*)0x7fff001fedbd = t801;
    *(uint8_t*)0x7fff001fedbc = t802;
    *(uint8_t*)0x7fff001fedbb = t803;
    *(uint8_t*)0x7fff001fedba = t804;
    *(uint8_t*)0x7fff001fedb9 = t805;
    *(uint64_t*)0x7fff001fedb8 = v8416;

    // 0x1406f4742: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t806;
    *(uint8_t*)0x7fff001fed7e = t807;
    *(uint8_t*)0x7fff001fed7d = t808;
    *(uint8_t*)0x7fff001fed7c = t809;
    *(uint8_t*)0x7fff001fed7b = t810;
    *(uint8_t*)0x7fff001fed7a = t811;
    *(uint8_t*)0x7fff001fed79 = t812;
    *(uint64_t*)0x7fff001fed78 = v8429;

    // 0x1406f4753: mov qword ptr [rax + rdi], r9
    *(uint8_t*)0x7fff001fed67 = t778;
    *(uint8_t*)0x7fff001fed66 = t779;
    *(uint8_t*)0x7fff001fed65 = t780;
    *(uint8_t*)0x7fff001fed64 = t781;
    *(uint8_t*)0x7fff001fed63 = t782;
    *(uint8_t*)0x7fff001fed62 = t783;
    *(uint8_t*)0x7fff001fed61 = t784;
    *(uint64_t*)0x7fff001fed60 = v8377;

    // 0x1406f478b: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001fed67 = t750;
    *(uint8_t*)0x7fff001fed66 = t751;
    *(uint8_t*)0x7fff001fed65 = t752;
    *(uint8_t*)0x7fff001fed64 = t753;
    *(uint8_t*)0x7fff001fed63 = t754;
    *(uint8_t*)0x7fff001fed62 = t755;
    *(uint8_t*)0x7fff001fed61 = t756;
    *(uint64_t*)0x7fff001fed60 = v8299;

    // 0x1406f47c3: mov qword ptr [rdi + rax], r11
    *(uint64_t*)0x7fff001fed60 = v8364;

    // 0x1406f47fb: mov qword ptr [rdi + rax], r14
    *(uint64_t*)0x7fff001fed60 = v8266;

    // 0x1406f4833: mov qword ptr [rdi + rax], rsi
    *(uint8_t*)0x7fff001fed67 = t757;
    *(uint8_t*)0x7fff001fed66 = t758;
    *(uint8_t*)0x7fff001fed65 = t759;
    *(uint8_t*)0x7fff001fed64 = t760;
    *(uint8_t*)0x7fff001fed63 = t761;
    *(uint8_t*)0x7fff001fed62 = t762;
    *(uint8_t*)0x7fff001fed61 = t763;
    *(uint64_t*)0x7fff001fed60 = v8312;

    // 0x1406f486b: mov qword ptr [rdi + rax], r8
    *(uint8_t*)0x7fff001fed67 = t799;
    *(uint8_t*)0x7fff001fed66 = t800;
    *(uint8_t*)0x7fff001fed65 = t801;
    *(uint8_t*)0x7fff001fed64 = t802;
    *(uint8_t*)0x7fff001fed63 = t803;
    *(uint8_t*)0x7fff001fed62 = t804;
    *(uint8_t*)0x7fff001fed61 = t805;
    *(uint64_t*)0x7fff001fed60 = v8416;

    // 0x1406f48a7: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001fed67 = t813;
    *(uint8_t*)0x7fff001fed66 = t814;
    *(uint8_t*)0x7fff001fed65 = t815;
    *(uint8_t*)0x7fff001fed64 = t816;
    *(uint8_t*)0x7fff001fed63 = t817;
    *(uint8_t*)0x7fff001fed62 = t818;
    *(uint8_t*)0x7fff001fed61 = t819;
    *(uint64_t*)0x7fff001fed60 = v8816;

    // 0x1406f48d2: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v8234;

    // 0x1406f48e3: mov qword ptr [rsi + rax], r13
    *(uint8_t*)0x7fff001fed67 = t792;
    *(uint8_t*)0x7fff001fed66 = t793;
    *(uint8_t*)0x7fff001fed65 = t794;
    *(uint8_t*)0x7fff001fed64 = t795;
    *(uint8_t*)0x7fff001fed63 = t796;
    *(uint8_t*)0x7fff001fed62 = t797;
    *(uint8_t*)0x7fff001fed61 = t798;
    *(uint64_t*)0x7fff001fed60 = v8403;

    // 0x1406f491b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x84;
    *(uint8_t*)0x7fff001fed16 = 0xcc;
    *(uint8_t*)0x7fff001fed15 = 0x16;
    *(uint8_t*)0x7fff001fed14 = 0xa;
    *(uint8_t*)0x7fff001fed13 = 0x45;
    *(uint8_t*)0x7fff001fed12 = 0x80;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v8932;

    // 0x1406f4925: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xa3;
    *(uint8_t*)0x7fff001fed1e = 0x54;
    *(uint8_t*)0x7fff001fed1d = 0xfe;
    *(uint8_t*)0x7fff001fed1c = 0xcf;
    *(uint8_t*)0x7fff001fed1b = 0x3;
    *(uint8_t*)0x7fff001fed1a = 0x4e;
    *(uint8_t*)0x7fff001fed19 = 0x3;
    *(uint64_t*)0x7fff001fed18 = v8951;

    // 0x1406f492f: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v8232;

    // 0x1406f4944: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fed60 = v8913;

    // 0x1406f494b: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x7b;
    *(uint8_t*)0x7fff001fecfe = 0x34;
    *(uint8_t*)0x7fff001fecfd = 0x69;
    *(uint8_t*)0x7fff001fecfc = 0xf4;
    *(uint8_t*)0x7fff001fecfb = 0xba;
    *(uint8_t*)0x7fff001fecfa = 0x9f;
    *(uint8_t*)0x7fff001fecf9 = 0x39;
    *(uint64_t*)0x7fff001fecf8 = v8995;

    // 0x1406f4994: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7fff001fed67 = 0x7b;
    *(uint8_t*)0x7fff001fed66 = 0x34;
    *(uint8_t*)0x7fff001fed65 = 0x69;
    *(uint8_t*)0x7fff001fed64 = 0xf4;
    *(uint64_t*)0x7fff001fed60 = v9014;

    // 0x1406f49af: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xaf05d5633b576e5;

    // 0x1406f49b2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1406f49c2: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xaf05d5633b576e6;

    // 0x1406f49c8: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v9144;

    // 0x1406f4a2e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfb90f9415c4662b3;

    // 0x1406f4a34: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9279;

    // 0x1406f4a47: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfb90f9415c4662b4;

    // 0x1406f4a4d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9309;

    // 0x1406f4a6d: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v7123;

    // 0x1406f4ad3: imul eax, r13d, 0x7fffe51
    *(bytes<0>*)<sym> = t820;

    // 0x1406f4ada: imul ecx, ecx, 0x1cb748f
    *(bytes<0>*)<sym> = t821;

    // 0x1406f4ae0: add ecx, eax
    *(bytes<0>*)<sym> = t822;

    // 0x1406f4ae6: add r12d, ecx
    *(bytes<0>*)<sym> = t823;

    // 0x1406f4aed: imul eax, r10d, 0x4ee469d
    *(bytes<0>*)<sym> = t824;

    // 0x1406f4af8: add r9d, eax
    *(bytes<0>*)<sym> = t825;

    // 0x1406f4afb: add r9d, r12d
    *(bytes<0>*)<sym> = t826;

    // 0x1406f4b14: cmp r14, r15
    *(bytes<0>*)<sym> = t827;

    // 0x1406f4b1a: cmp rdi, r15
    *(bytes<0>*)<sym> = t828;

    // 0x1406f4b1d: adc eax, r9d
    *(bytes<0>*)<sym> = t829;

    // 0x1406f4b2a: mov dword ptr [rcx + r8], edx
    *(uint8_t*)0x7fff001fed63 = 0x72;
    *(uint8_t*)0x7fff001fed62 = 0x4c;
    *(uint8_t*)0x7fff001fed61 = 0xc7;
    *(uint32_t*)0x7fff001fed60 = 0x724cc730;

    // 0x1406f4b34: shl eax, 0x12
    *(bytes<0>*)<sym> = t830;

    // 0x1406f4b37: or edi, eax
    *(bytes<0>*)<sym> = t831;

    // 0x1406f4b39: shl ecx, 0x11
    *(bytes<0>*)<sym> = t832;

    // 0x1406f4b3c: and edi, 0x138ff51
    *(bytes<0>*)<sym> = t833;

    // 0x1406f4b4c: cmp r11, rax
    *(bytes<0>*)<sym> = t834;

    // 0x1406f4b4f: adc r12d, ecx
    *(bytes<0>*)<sym> = t835;

    // 0x1406f4b55: cmp r11, rsi
    *(bytes<0>*)<sym> = t836;

    // 0x1406f4b58: sbb r12d, edi
    *(bytes<0>*)<sym> = t837;

    // 0x1406f4b5b: add r12d, 0x49c7fa8
    *(bytes<0>*)<sym> = t838;

    // 0x1406f4b69: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t839;
    *(uint8_t*)0x7fff001fed36 = t840;
    *(uint8_t*)0x7fff001fed35 = t841;
    *(uint8_t*)0x7fff001fed34 = t842;
    *(uint8_t*)0x7fff001fed33 = t843;
    *(uint8_t*)0x7fff001fed32 = t844;
    *(uint8_t*)0x7fff001fed31 = t845;
    *(uint64_t*)0x7fff001fed30 = v9696;

    // 0x1406f4bc9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9790;

    // 0x1406f4c0c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x7b;
    *(uint8_t*)0x7fff001fed2e = 0x34;
    *(uint8_t*)0x7fff001fed2d = 0x69;
    *(uint8_t*)0x7fff001fed2c = 0xf4;
    *(uint8_t*)0x7fff001fed2b = 0x72;
    *(uint8_t*)0x7fff001fed2a = 0x4c;
    *(uint8_t*)0x7fff001fed29 = 0xc7;
    *(uint64_t*)0x7fff001fed28 = v9869;

    // 0x1406f4c19: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x33;
    *(uint8_t*)0x7fff001fed49 = 0x7b;
    *(uint64_t*)0x7fff001fed48 = v9884;

    // 0x1406f4c27: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v9907;

    // 0x1406f4cc2: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0xfa;
    *(uint8_t*)0x7fff001fed56 = 0xae;
    *(uint8_t*)0x7fff001fed55 = 0x1f;
    *(uint8_t*)0x7fff001fed54 = 0xce;
    *(uint8_t*)0x7fff001fed53 = 0x45;
    *(uint8_t*)0x7fff001fed52 = 0x96;
    *(uint8_t*)0x7fff001fed51 = 0xd;
    *(uint64_t*)0x7fff001fed50 = v10082;

    // 0x1406f4d87: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v10297;

    // 0x1406f4e3e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v10514;

    // 0x1406f4e46: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v10529;

    // 0x1406f4e4d: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t846;
    *(uint8_t*)0x7fff001fed3e = t847;
    *(uint8_t*)0x7fff001fed3d = t848;
    *(uint8_t*)0x7fff001fed3c = t849;
    *(uint8_t*)0x7fff001fed3b = t850;
    *(uint8_t*)0x7fff001fed3a = t851;
    *(uint8_t*)0x7fff001fed39 = t852;
    *(uint64_t*)0x7fff001fed38 = v10544;

    // 0x1406f4ea5: cmp r9, rax
    *(bytes<0>*)<sym> = t853;

    // 0x1406f4eda: and r10d, esi
    *(bytes<0>*)<sym> = t854;

    // 0x1406f4edd: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t855;
    *(uint8_t*)0x7fff001fedfe = t856;
    *(uint8_t*)0x7fff001fedfd = t857;
    *(uint8_t*)0x7fff001fedfc = t858;
    *(uint8_t*)0x7fff001fedfb = t859;
    *(uint8_t*)0x7fff001fedfa = t860;
    *(uint8_t*)0x7fff001fedf9 = t861;
    *(uint64_t*)0x7fff001fedf8 = v10710;

    // 0x1406f4faf: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10957;

    // 0x1406f4ff6: and r14d, r10d
    *(bytes<0>*)<sym> = t862;

    // 0x1406f4ff9: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t863;
    *(uint8_t*)0x7fff001feda6 = t864;
    *(uint8_t*)0x7fff001feda5 = t865;
    *(uint8_t*)0x7fff001feda4 = t866;
    *(uint8_t*)0x7fff001feda3 = t867;
    *(uint8_t*)0x7fff001feda2 = t868;
    *(uint8_t*)0x7fff001feda1 = t869;
    *(uint64_t*)0x7fff001feda0 = v11048;

    // 0x1406f500a: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t870;
    *(uint8_t*)0x7fff001fed46 = t871;
    *(uint8_t*)0x7fff001fed45 = t872;
    *(uint8_t*)0x7fff001fed44 = t873;
    *(uint8_t*)0x7fff001fed43 = t874;
    *(uint8_t*)0x7fff001fed42 = t875;
    *(uint8_t*)0x7fff001fed41 = t876;
    *(uint64_t*)0x7fff001fed40 = v11077;

    // 0x1406f511b: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x4c;

    // 0x1406f5124: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0xea;
    *(uint8_t*)0x7fff001fedae = 0xd5;
    *(uint8_t*)0x7fff001fedad = 0x3b;
    *(uint8_t*)0x7fff001fedac = 0xb0;
    *(uint8_t*)0x7fff001fedab = 0xed;
    *(uint8_t*)0x7fff001fedaa = 0x9e;
    *(uint8_t*)0x7fff001feda9 = 0xa7;
    *(uint64_t*)0x7fff001feda8 = v8190;

    // 0x1406f513f: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11441;

    // 0x1406f5268: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11791;

    // 0x1406f52b6: cmp r14, rcx
    *(bytes<0>*)<sym> = t877;

    // 0x1406f52d4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11904;

    // 0x1406f5316: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t878;
    *(uint8_t*)0x7fff001fedce = t879;
    *(uint8_t*)0x7fff001fedcd = t880;
    *(uint8_t*)0x7fff001fedcc = t881;
    *(uint8_t*)0x7fff001fedcb = t882;
    *(uint8_t*)0x7fff001fedca = t883;
    *(uint8_t*)0x7fff001fedc9 = t884;
    *(uint64_t*)0x7fff001fedc8 = v11981;

    // 0x1406f5357: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t885;
    *(uint8_t*)0x7fff001fee16 = t886;
    *(uint8_t*)0x7fff001fee15 = t887;
    *(uint8_t*)0x7fff001fee14 = t888;
    *(uint8_t*)0x7fff001fee13 = t889;
    *(uint8_t*)0x7fff001fee12 = t890;
    *(uint8_t*)0x7fff001fee11 = t891;
    *(uint64_t*)0x7fff001fee10 = v12075;

    // 0x1406f5374: cmp rcx, 4
    *(bytes<0>*)<sym> = t892;

    // 0x1406f5378: adc edi, 0
    *(bytes<0>*)<sym> = t893;

    // 0x1406f5390: mov qword ptr [rax + rsi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12133;

    // 0x1406f53d9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t894;
    *(uint8_t*)0x7fff001fee1e = t895;
    *(uint8_t*)0x7fff001fee1d = t896;
    *(uint8_t*)0x7fff001fee1c = t897;
    *(uint8_t*)0x7fff001fee1b = t898;
    *(uint8_t*)0x7fff001fee1a = t899;
    *(uint8_t*)0x7fff001fee19 = t900;
    *(uint64_t*)0x7fff001fee18 = v12232;

    // 0x1406f53fe: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t901;
    *(uint8_t*)0x7fff001fedc6 = t902;
    *(uint8_t*)0x7fff001fedc5 = t903;
    *(uint8_t*)0x7fff001fedc4 = t904;
    *(uint8_t*)0x7fff001fedc3 = t905;
    *(uint8_t*)0x7fff001fedc2 = t906;
    *(uint8_t*)0x7fff001fedc1 = t907;
    *(uint64_t*)0x7fff001fedc0 = v12261;

    // 0x1406f5444: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12073;

    // 0x1406f545a: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t908;
    *(uint8_t*)0x7fff001fee46 = t909;
    *(uint8_t*)0x7fff001fee45 = t910;
    *(uint8_t*)0x7fff001fee44 = t911;
    *(uint8_t*)0x7fff001fee43 = t912;
    *(uint8_t*)0x7fff001fee42 = t913;
    *(uint8_t*)0x7fff001fee41 = t914;
    *(uint64_t*)0x7fff001fee40 = v12466;

    // 0x1406f545d: mov qword ptr [r14 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t915;
    *(uint8_t*)0x7fff001fee4e = t916;
    *(uint8_t*)0x7fff001fee4d = t917;
    *(uint8_t*)0x7fff001fee4c = t918;
    *(uint8_t*)0x7fff001fee4b = t919;
    *(uint8_t*)0x7fff001fee4a = t920;
    *(uint8_t*)0x7fff001fee49 = t921;
    *(uint64_t*)0x7fff001fee48 = v12456;

    // 0x1406f547f: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t922;
    *(uint8_t*)0x7fff001fedd6 = t923;
    *(uint8_t*)0x7fff001fedd5 = t924;
    *(uint8_t*)0x7fff001fedd4 = t925;
    *(uint8_t*)0x7fff001fedd3 = t926;
    *(uint8_t*)0x7fff001fedd2 = t927;
    *(uint8_t*)0x7fff001fedd1 = t928;
    *(uint64_t*)0x7fff001fedd0 = v12221;

    // 0x1406f54f7: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t929;
    *(uint8_t*)0x7fff001fee76 = t930;
    *(uint8_t*)0x7fff001fee75 = t931;
    *(uint8_t*)0x7fff001fee74 = t932;
    *(uint8_t*)0x7fff001fee73 = t933;
    *(uint8_t*)0x7fff001fee72 = t934;
    *(uint8_t*)0x7fff001fee71 = t935;
    *(uint64_t*)0x7fff001fee70 = v12694;

    // 0x1406f54ff: mov qword ptr [r14 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t936;
    *(uint8_t*)0x7fff001fee8e = t937;
    *(uint8_t*)0x7fff001fee8d = t938;
    *(uint8_t*)0x7fff001fee8c = t939;
    *(uint8_t*)0x7fff001fee8b = t940;
    *(uint8_t*)0x7fff001fee8a = t941;
    *(uint8_t*)0x7fff001fee89 = t942;
    *(uint64_t*)0x7fff001fee88 = v12713;

    // 0x1406f551b: mov qword ptr [r14 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t943;
    *(uint8_t*)0x7fff001fee96 = t944;
    *(uint8_t*)0x7fff001fee95 = t945;
    *(uint8_t*)0x7fff001fee94 = t946;
    *(uint8_t*)0x7fff001fee93 = t947;
    *(uint8_t*)0x7fff001fee92 = t948;
    *(uint8_t*)0x7fff001fee91 = t949;
    *(uint64_t*)0x7fff001fee90 = v12742;

    // 0x1406f551f: mov qword ptr [r14 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t950;
    *(uint8_t*)0x7fff001feece = t951;
    *(uint8_t*)0x7fff001feecd = t952;
    *(uint8_t*)0x7fff001feecc = t953;
    *(uint8_t*)0x7fff001feecb = t954;
    *(uint8_t*)0x7fff001feeca = t955;
    *(uint8_t*)0x7fff001feec9 = t956;
    *(uint64_t*)0x7fff001feec8 = v12526;

    // 0x1406f5564: or r13d, r14d
    *(bytes<0>*)<sym> = t957;

    // 0x1406f5567: cmp r8, rdi
    *(bytes<0>*)<sym> = v12810;

    // 0x1406f556a: adc r9d, r14d
    *(bytes<0>*)<sym> = t958;

    // 0x1406f5570: cmp r8, rax
    *(bytes<0>*)<sym> = t959;

    // 0x1406f5573: sbb r9d, r13d
    *(bytes<0>*)<sym> = t960;

    // 0x1406f559b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12937;

    // 0x1406f559f: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11514;

    // 0x1406f55ce: or ecx, eax
    *(bytes<0>*)<sym> = t961;

    // 0x1406f55d0: cmp rsi, r8
    *(bytes<0>*)<sym> = v12983;

    // 0x1406f55d3: adc r10d, eax
    *(bytes<0>*)<sym> = t962;

    // 0x1406f55d9: cmp rsi, r11
    *(bytes<0>*)<sym> = t963;

    // 0x1406f55dc: sbb r10d, ecx
    *(bytes<0>*)<sym> = t964;

    // 0x1406f5608: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t965;
    *(uint8_t*)0x7fff001fef2e = t966;
    *(uint8_t*)0x7fff001fef2d = t967;
    *(uint8_t*)0x7fff001fef2c = t968;
    *(uint8_t*)0x7fff001fef2b = t969;
    *(uint8_t*)0x7fff001fef2a = t970;
    *(uint8_t*)0x7fff001fef29 = t971;
    *(uint64_t*)0x7fff001fef28 = v13121;

    // 0x1406f5654: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13185;

    // 0x1406f56ae: mov qword ptr [rdi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t972;
    *(uint8_t*)0x7fff001fef36 = t973;
    *(uint8_t*)0x7fff001fef35 = t974;
    *(uint8_t*)0x7fff001fef34 = t975;
    *(uint8_t*)0x7fff001fef33 = t976;
    *(uint8_t*)0x7fff001fef32 = t977;
    *(uint8_t*)0x7fff001fef31 = t978;
    *(uint64_t*)0x7fff001fef30 = v13296;

    // 0x1406f56da: mov qword ptr [rbx + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v13349;

    // 0x1406f56f7: mov qword ptr [rbx + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t979;
    *(uint8_t*)0x7fff001fef46 = t980;
    *(uint8_t*)0x7fff001fef45 = t981;
    *(uint8_t*)0x7fff001fef44 = t982;
    *(uint8_t*)0x7fff001fef43 = t983;
    *(uint8_t*)0x7fff001fef42 = t984;
    *(uint8_t*)0x7fff001fef41 = t985;
    *(uint64_t*)0x7fff001fef40 = v13384;

    // 0x1406f5701: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t986;
    *(uint8_t*)0x7fff001fedf6 = t987;
    *(uint8_t*)0x7fff001fedf5 = t988;
    *(uint8_t*)0x7fff001fedf4 = t989;
    *(uint8_t*)0x7fff001fedf3 = t990;
    *(uint8_t*)0x7fff001fedf2 = t991;
    *(uint8_t*)0x7fff001fedf1 = t992;
    *(uint64_t*)0x7fff001fedf0 = v13403;

    // 0x1406f57c3: mov qword ptr [r9 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t993;
    *(uint8_t*)0x7fff001fef9e = t994;
    *(uint8_t*)0x7fff001fef9d = t995;
    *(uint8_t*)0x7fff001fef9c = t996;
    *(uint8_t*)0x7fff001fef9b = t997;
    *(uint8_t*)0x7fff001fef9a = t998;
    *(uint8_t*)0x7fff001fef99 = t999;
    *(uint64_t*)0x7fff001fef98 = v13620;

    // 0x1406f57f4: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1000;
    *(uint8_t*)0x7fff001fefb6 = t1001;
    *(uint8_t*)0x7fff001fefb5 = t1002;
    *(uint8_t*)0x7fff001fefb4 = t1003;
    *(uint8_t*)0x7fff001fefb3 = t1004;
    *(uint8_t*)0x7fff001fefb2 = t1005;
    *(uint8_t*)0x7fff001fefb1 = t1006;
    *(uint64_t*)0x7fff001fefb0 = v13699;

    // 0x1406f5853: mov qword ptr [r13 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t1007;
    *(uint8_t*)0x7fff001fefde = t1008;
    *(uint8_t*)0x7fff001fefdd = t1009;
    *(uint8_t*)0x7fff001fefdc = t1010;
    *(uint8_t*)0x7fff001fefdb = t1011;
    *(uint8_t*)0x7fff001fefda = t1012;
    *(uint8_t*)0x7fff001fefd9 = t1013;
    *(uint64_t*)0x7fff001fefd8 = v13792;

    // 0x1406f58b0: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1014;
    *(uint8_t*)0x7fff001fefe6 = t1015;
    *(uint8_t*)0x7fff001fefe5 = t1016;
    *(uint8_t*)0x7fff001fefe4 = t1017;
    *(uint8_t*)0x7fff001fefe3 = t1018;
    *(uint8_t*)0x7fff001fefe2 = t1019;
    *(uint8_t*)0x7fff001fefe1 = t1020;
    *(uint64_t*)0x7fff001fefe0 = v13897;

    // 0x1403d9250: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x92;
    *(uint64_t*)0x7fff001fee38 = 0x1403d9255;

    // 0x1403d925d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x92;
    *(uint64_t*)0x7fff001feff8 = 0x1403d9261;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1021;
    *(uint8_t*)0x7fff001feff6 = t1022;
    *(uint8_t*)0x7fff001feff5 = t1023;
    *(uint8_t*)0x7fff001feff4 = t1024;
    *(uint8_t*)0x7fff001feff3 = t1025;
    *(uint8_t*)0x7fff001feff2 = t1026;
    *(uint8_t*)0x7fff001feff1 = t1027;
    *(uint64_t*)0x7fff001feff0 = v14050;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1028;
    *(uint8_t*)0x7fff001fefee = t1029;
    *(uint8_t*)0x7fff001fefed = t1030;
    *(uint8_t*)0x7fff001fefec = t1031;
    *(uint8_t*)0x7fff001fefeb = t1032;
    *(uint8_t*)0x7fff001fefea = t1033;
    *(uint8_t*)0x7fff001fefe9 = t1034;
    *(uint64_t*)0x7fff001fefe8 = v14058;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1035;
    *(uint8_t*)0x7fff001fefe6 = t1036;
    *(uint8_t*)0x7fff001fefe5 = t1037;
    *(uint8_t*)0x7fff001fefe4 = t1038;
    *(uint8_t*)0x7fff001fefe3 = t1039;
    *(uint8_t*)0x7fff001fefe2 = t1040;
    *(uint8_t*)0x7fff001fefe1 = t1041;
    *(uint64_t*)0x7fff001fefe0 = v14090;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1042;
    *(uint8_t*)0x7fff001fefde = t1043;
    *(uint8_t*)0x7fff001fefdd = t1044;
    *(uint8_t*)0x7fff001fefdc = t1045;
    *(uint8_t*)0x7fff001fefdb = t1046;
    *(uint8_t*)0x7fff001fefda = t1047;
    *(uint8_t*)0x7fff001fefd9 = t1048;
    *(uint64_t*)0x7fff001fefd8 = v14088;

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
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1052;
    *(uint8_t*)0x0 = t1052;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1053;
    *(uint8_t*)0x0 = t1053;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1057;
    *(uint8_t*)0x0 = t1057;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;
```
