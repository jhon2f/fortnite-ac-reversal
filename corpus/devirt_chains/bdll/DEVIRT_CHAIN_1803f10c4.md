# Devirtualized pseudocode — chain bdll_1803f10c4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f10c4` |
| seed | `0xc5125171ae437460` |
| insns_emulated | `4000` |
| expected_insns | `1007` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1815342cb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3589 |
| raw mem_writes | 2958 |
| stmts after lifting | 6547 |
| constant-only writes before fold | 4196 |
| constant-only writes after fold  | 4196 |
| byte-stores coalesced | 318 |
| stmts killed by DCE | 3112 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feb70
   rip = 0x1815342cd
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2054), 0x0)
    t2 = (v3197 + v3233)
    t3 = zext<?>(v3335)
    t4 = concat(extract<63:8>(v3336), 0x1)
    t5 = (v3621 - v3623)
    t6 = (v2879 + v3625)
    t7 = (v3633 - v3614)
    t8 = (v3674 & v3672)
    t9 = (0x8 + v3623)
   t10 = (v3683 & v3672)
   t11 = (v3692 >> 0x27)
   t12 = zext<?>(v3709)
   t13 = (v3685 + v3625)
   t14 = (v3710 << 0x27)
   t15 = (v3718 + v3726)
   t16 = (v3733 - v3614)
   t17 = (v3741 - v3649)
   t18 = (v3614 + v3623)
   t19 = (v3757 + v3649)
   t20 = (v3233 + v3121)
   t21 = (v4282 - v4278)
   t22 = (v4298 - v4278)
   t23 = (v4300 - v4316)
   t24 = (v4308 + v4316)
   t25 = (v4336 + v4328)
   t26 = (v4373 ^ v4369)
   t27 = (v4375 * v4369)
   t28 = (v4386 >> 0x3c)
   t29 = (v4395 >> 0x20)
   t30 = (v4397 >> (zext<64>(extract<7:0>(v4388)) & 0x3f))
   t31 = (v4404 ^ v4382)
   t32 = (v4422 ^ v4420)
   t33 = (v4424 * v4420)
   t34 = (v4435 >> 0x3c)
   t35 = (v4444 >> 0x20)
   t36 = (v4446 >> (zext<64>(extract<7:0>(v4437)) & 0x3f))
   t37 = (v4418 * v4369)
   t38 = (v4453 ^ v4431)
   t39 = (v4464 * v4420)
   t40 = (v4477 ^ v4475)
   t41 = (v4479 * v4475)
   t42 = (v4490 >> 0x3c)
   t43 = (v4499 >> 0x20)
   t44 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
   t45 = (v4508 ^ v4486)
   t46 = (v4515 * v4475)
   t47 = (v4522 ^ v4471)
   t48 = (v4533 ^ v4526)
   t49 = (v4544 ^ v4542)
   t50 = (v4546 * v4542)
   t51 = (v4557 >> 0x3c)
   t52 = (v4566 >> 0x20)
   t53 = (v4568 >> (zext<64>(extract<7:0>(v4559)) & 0x3f))
   t54 = (v4575 ^ v4553)
   t55 = (v4582 * v4542)
   t56 = (v4589 ^ v4471)
   t57 = (v4600 ^ v4593)
   t58 = (v4669 ^ v4471)
   t59 = (v4689 + v4671)
   t60 = (v4602 | v4535)
   t61 = concat(0x0, ((v4711 == 1) ? 0x1 : 0x0))
   t62 = (v4717 ^ v4715)
   t63 = (v4719 * v4715)
   t64 = (v4730 >> 0x3c)
   t65 = (v4739 >> 0x20)
   t66 = (v4741 >> (zext<64>(extract<7:0>(v4732)) & 0x3f))
   t67 = (v4748 ^ v4726)
   t68 = (v4755 * v4715)
   t69 = (v4762 ^ v4471)
   t70 = concat(0x0, ((v4781 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4804)
   t72 = (v4691 * v4805)
   t73 = (v4953 - v4929)
   t74 = (v4963 + v4929)
   t75 = (v5345 - v5337)
   t76 = (v5355 + v5347)
   t77 = (v5514 - v5431)
   t78 = concat(extract<63:8>(v4929), 0x0)
   t79 = zext<?>(v5735)
   t80 = concat(extract<63:8>(v5736), 0x0)
   t81 = (v5854 - v5431)
   t82 = (v5856 - v5537)
   t83 = (v5872 + v5864)
   t84 = (v5886 ^ v5882)
   t85 = (v5888 * v5882)
   t86 = (v5899 >> 0x3c)
   t87 = (v5908 >> 0x20)
   t88 = (v5910 >> (zext<64>(extract<7:0>(v5901)) & 0x3f))
   t89 = (v5926 ^ v5924)
   t90 = (v5928 * v5924)
   t91 = (v5939 >> 0x3c)
   t92 = (v5948 >> 0x20)
   t93 = (v5950 >> (zext<64>(extract<7:0>(v5941)) & 0x3f))
   t94 = (v5917 ^ v5895)
   t95 = (v5964 * v5882)
   t96 = (v5957 ^ v5935)
   t97 = (v5975 * v5924)
   t98 = (v5982 ^ v5971)
   t99 = (v5993 ^ v5986)
  t100 = (v6004 ^ v6002)
  t101 = (v6006 * v6002)
  t102 = (v6017 >> 0x3c)
  t103 = (v6026 >> 0x20)
  t104 = (v6028 >> (zext<64>(extract<7:0>(v6019)) & 0x3f))
  t105 = (v6035 ^ v6013)
  t106 = (v6042 * v6002)
  t107 = (v6049 ^ v5971)
  t108 = (v6060 ^ v6053)
  t109 = (v6071 ^ v6069)
  t110 = (v6073 * v6069)
  t111 = (v6084 >> 0x3c)
  t112 = (v6093 >> 0x20)
  t113 = (v6095 >> (zext<64>(extract<7:0>(v6086)) & 0x3f))
  t114 = (v6062 | v5995)
  t115 = (v6102 ^ v6080)
  t116 = (v6116 * v6069)
  t117 = (v6123 ^ v5971)
  t118 = (v6134 ^ v6127)
  t119 = (v6180 + v5431)
  t120 = (v6190 - v6182)
  t121 = (v6136 | v6109)
  t122 = concat(0x0, ((v6229 == 1) ? 0x1 : 0x0))
  t123 = (v6237 ^ v6233)
  t124 = (v6239 * v6233)
  t125 = (v6250 >> 0x3c)
  t126 = (v6259 >> 0x20)
  t127 = (v6261 >> (zext<64>(extract<7:0>(v6252)) & 0x3f))
  t128 = (v6268 ^ v6246)
  t129 = (v6275 * v6233)
  t130 = (v6282 ^ v5971)
  t131 = (v6286 - v5431)
  t132 = (v6293 - v5537)
  t133 = (v6325 + v6317)
  t134 = (v6182 + v2792)
  t135 = (v6351 + v6343)
  t136 = (v6404 - v6408)
  t137 = (v6427 + v6408)
  t138 = (v6408 & 0xffffffffffffff00)
  t139 = (v6465 | v6458)
  t140 = (v6474 * v6467)
  t141 = (v6467 - v6450)
  t142 = (v6476 - v6450)
  t143 = (v6494 - v6490)
  t144 = (v6512 - v6450)
  t145 = (v6514 - v6490)
  t146 = (v6490 + v6450)
  t147 = (v6583 - v6581)
  t148 = (v6581 + v6595)
  t149 = (v6601 - v6608)
  t150 = (v6624 + v6616)
  t151 = (v6608 + v6634)
  t152 = (v6634 + v6595)
  t153 = (v6585 - v6646)
  t154 = (v6662 - v6638)
  t155 = (v6706 - v6704)
  t156 = (v6716 + v6704)
  t157 = (v6730 - v6720)
  t158 = (v6746 * v6728)
  t159 = (v6748 - v6740)
  t160 = (v6752 - v6742)
  t161 = (v6768 - v6740)
  t162 = (v6770 - v6742)
  t163 = (v6742 + v6740)
  t164 = (v6728 - v6828)
  t165 = (v6838 + v6828)
  t166 = (v6857 - v6842)
  t167 = (v6871 - v6842)
  t168 = (v6873 - v6867)
  t169 = (v6867 + v6842)
  t170 = (v6909 - v6911)
  t171 = (v6921 + v6913)
  t172 = concat(extract<63:8>(v6573), 0x1)
  t173 = concat(extract<63:8>(v6573), 0x0)
  t174 = (v7059 + v7053)
  t175 = (v7106 * v7124)
  t176 = (v7120 - v7126)
  t177 = (v7138 + v7130)
  t178 = (v7162 + v7130)
  t179 = (v7164 - v7158)
  t180 = (v7182 + v7172)
  t181 = (v7196 + v7130)
  t182 = (v7200 - v7180)
  t183 = (v7214 - v7210)
  t184 = (v7230 + v7222)
  t185 = (v7240 - v7180)
  t186 = (v7254 - v7210)
  t187 = (v7126 + v7116)
  t188 = (v7282 + v7180)
  t189 = (v7290 + v7210)
  t190 = (v7314 + v7306)
  t191 = (v7546 + v4671)
  t192 = (v7548 * v7124)
  t193 = (v7560 - v7556)
  t194 = (v7556 + v7570)
  t195 = (v7580 - v7572)
  t196 = (v7606 + v7604)
  t197 = (v7624 + v7616)
  t198 = (v7686 * v7124)
  t199 = (v7692 * v7124)
  t200 = (v7698 + v7694)
  t201 = (v7694 - v7708)
  t202 = (v7720 + v7712)
  t203 = (v7742 + v7734)
  t204 = (v7734 - v7752)
  t205 = (v7764 + v7756)
  t206 = (v7786 + v7778)
  t207 = (v7808 + v7800)
  t208 = (v7688 + v7194)
  t209 = (v7822 + v7708)
  t210 = (v7838 + v7752)
  t211 = (v7878 + v7870)
  t212 = (v7880 + v6385)
  t213 = (v9438 * v8961)
  t214 = zext<?>(v9444)
  t215 = zext<?>(v9447)
  t216 = zext<?>(v9464)
  t217 = zext<?>(v9469)
  t218 = (v9497 >> 0x17)
  t219 = zext<?>(v9506)
  t220 = zext<?>(v9509)
  t221 = concat(0x0, (((~(v9526) & ~(v9530)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v9534)
  t223 = zext<?>(v9543)
  t224 = (v9544 << 0x17)
  t225 = (v9470 | v9548)
  t226 = zext<?>(v9562)
  t227 = (v9577 >> 0x2e)
  t228 = zext<?>(v9586)
  t229 = concat(0x0, (((~(v9604) & ~(v9608)) == 1) ? 0x1 : 0x0))
  t230 = concat(0x0, ((v9624 == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v9628)
  t232 = zext<?>(v9636)
  t233 = zext<?>(v9644)
  t234 = (v9555 & v9653)
  t235 = (v9672 + v9655)
  t236 = (v9645 << 0x2e)
  t237 = (v9680 + v9688)
  t238 = zext<?>(v9932)
  t239 = zext<?>(v9941)
  t240 = concat(0x0, (((~(v9982) & ~(v9986)) == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v9990)
  t242 = zext<?>(v9999)
  t243 = (v10000 << 0x17)
  t244 = (v9942 | v10010)
  t245 = zext<?>(v10031)
  t246 = zext<?>(v10040)
  t247 = concat(0x0, (((~(v10057) & ~(v10061)) == 1) ? 0x1 : 0x0))
  t248 = concat(0x0, ((v10077 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v10081)
  t250 = zext<?>(v10089)
  t251 = zext<?>(v10097)
  t252 = (v10098 << 0x2e)
  t253 = (v10017 & v9897)
  t254 = (v10113 - v9906)
  t255 = (v10120 + v10106)
  t256 = zext<?>(v10164)
  t257 = zext<?>(v10176)
  t258 = zext<?>(v10181)
  t259 = zext<?>(v10190)
  t260 = zext<?>(v10201)
  t261 = zext<?>(v10213)
  t262 = zext<?>(v10227)
  t263 = zext<?>(v10235)
  t264 = zext<?>(v10291)
  t265 = zext<?>(v10299)
  t266 = zext<?>(v10318)
  t267 = zext<?>(v10323)
  t268 = zext<?>(v10331)
  t269 = zext<?>(v10339)
  t270 = zext<?>(v10349)
  t271 = zext<?>(v10357)
  t272 = zext<?>(v10365)
  t273 = zext<?>(v10370)
  t274 = zext<?>(v10380)
  t275 = zext<?>(v10388)
  t276 = zext<?>(v10433)
  t277 = zext<?>(v10441)
  t278 = zext<?>(v10449)
  t279 = zext<?>(v10468)
  t280 = zext<?>(v10559)
  t281 = zext<?>(v10567)
  t282 = zext<?>(v10579)
  t283 = zext<?>(v10587)
  t284 = concat(extract<63:8>(v10611), (extract<7:0>(v10190) >> 0x4))
  t285 = zext<?>(v10636)
  t286 = zext<?>(v10768)
  t287 = zext<?>(v10771)
  t288 = zext<?>(v10779)
  t289 = (v10791 ^ v10787)
  t290 = (v10793 * v10787)
  t291 = (v10804 >> 0x3c)
  t292 = (v10813 >> 0x20)
  t293 = (v10815 >> (zext<64>(extract<7:0>(v10806)) & 0x3f))
  t294 = zext<?>(v10829)
  t295 = (v10822 ^ v10800)
  t296 = (v10844 * v10787)
  t297 = (v10857 ^ v10855)
  t298 = (v10859 * v10855)
  t299 = (v10870 >> 0x3c)
  t300 = (v10879 >> 0x20)
  t301 = (v10881 >> (zext<64>(extract<7:0>(v10872)) & 0x3f))
  t302 = (v10888 ^ v10866)
  t303 = (v10895 * v10855)
  t304 = (v10851 ^ v10902)
  t305 = (v10913 + v10906)
  t306 = (v10925 ^ v10923)
  t307 = (v10927 * v10923)
  t308 = (v10938 >> 0x3c)
  t309 = (v10947 >> 0x20)
  t310 = (v10949 >> (zext<64>(extract<7:0>(v10940)) & 0x3f))
  t311 = (v10956 ^ v10934)
  t312 = (v10963 * v10923)
  t313 = (v10970 ^ v10902)
  t314 = (v10983 ^ v10981)
  t315 = (v10985 * v10981)
  t316 = (v10996 >> 0x3c)
  t317 = (v11005 >> 0x20)
  t318 = (v11007 >> (zext<64>(extract<7:0>(v10998)) & 0x3f))
  t319 = (v11021 ^ v10974)
  t320 = (v11014 ^ v10992)
  t321 = (v11030 * v10981)
  t322 = (v11037 ^ v10902)
  t323 = (v11048 ^ v11041)
  t324 = (v11050 | v11023)
  t325 = concat(0x0, ((v11069 == 1) ? 0x1 : 0x0))
  t326 = (v11075 ^ v11073)
  t327 = (v11077 * v11073)
  t328 = (v11088 >> 0x3c)
  t329 = (v11097 >> 0x20)
  t330 = (v11099 >> (zext<64>(extract<7:0>(v11090)) & 0x3f))
  t331 = (v11106 ^ v11084)
  t332 = (v11113 * v11073)
  t333 = (v11120 ^ v10902)
  t334 = concat(0x0, ((v11139 == 1) ? 0x1 : 0x0))
  t335 = zext<?>(v11145)
  t336 = (v11153 * v10915)
  t337 = (v11379 - v11201)
  t338 = (v11381 + 0x2ed2e)
  t339 = (v11595 - v11587)
  t340 = (v11605 + v11597)
  t341 = (v11619 ^ v11615)
  t342 = (v11621 * v11615)
  t343 = (v11632 >> 0x3c)
  t344 = (v11641 >> 0x20)
  t345 = (v11643 >> (zext<64>(extract<7:0>(v11634)) & 0x3f))
  t346 = (v11650 ^ v11628)
  t347 = (v11679 * v11615)
  t348 = (v11692 ^ v11690)
  t349 = (v11694 * v11690)
  t350 = (v11705 >> 0x3c)
  t351 = (v11714 >> 0x20)
  t352 = (v11716 >> (zext<64>(extract<7:0>(v11707)) & 0x3f))
  t353 = (v11723 ^ v11701)
  t354 = (v11730 * v11690)
  t355 = (v11686 ^ v11737)
  t356 = (v11750 ^ v11748)
  t357 = (v11752 * v11748)
  t358 = (v11763 >> 0x3c)
  t359 = (v11772 >> 0x20)
  t360 = (v11774 >> (zext<64>(extract<7:0>(v11765)) & 0x3f))
  t361 = (v11788 ^ v11741)
  t362 = (v11781 ^ v11759)
  t363 = (v11797 * v11748)
  t364 = (v11804 ^ v11737)
  t365 = (v11815 ^ v11808)
  t366 = (v11817 | v11790)
  t367 = (v11833 ^ v11831)
  t368 = (v11835 * v11831)
  t369 = (v11846 >> 0x3c)
  t370 = (v11855 >> 0x20)
  t371 = (v11857 >> (zext<64>(extract<7:0>(v11848)) & 0x3f))
  t372 = (v11864 ^ v11842)
  t373 = (v11871 * v11831)
  t374 = (v11878 ^ v11737)
  t375 = (v11889 ^ v11882)
  t376 = (v11945 - v11937)
  t377 = (v11891 | v11824)
  t378 = concat(0x0, ((v11984 == 1) ? 0x1 : 0x0))
  t379 = (v11990 ^ v11988)
  t380 = (v11992 * v11988)
  t381 = (v12003 >> 0x3c)
  t382 = (v12012 >> 0x20)
  t383 = (v12014 >> (zext<64>(extract<7:0>(v12005)) & 0x3f))
  t384 = (v12021 ^ v11999)
  t385 = (v12028 * v11988)
  t386 = (v12035 ^ v11737)
  t387 = (v12057 - v11937)
  t388 = (v12075 + v12067)
  t389 = (v12128 - v12120)
  t390 = (v12138 * v8961)
  t391 = (v12146 ^ v12144)
  t392 = (v12148 * v12144)
  t393 = (v12159 >> 0x3c)
  t394 = (v12168 >> 0x20)
  t395 = (v12170 >> (zext<64>(extract<7:0>(v12161)) & 0x3f))
  t396 = (v12186 ^ v12184)
  t397 = (v12188 * v12184)
  t398 = (v12199 >> 0x3c)
  t399 = (v12208 >> 0x20)
  t400 = (v12210 >> (zext<64>(extract<7:0>(v12201)) & 0x3f))
  t401 = (v12177 ^ v12155)
  t402 = (v12224 * v12144)
  t403 = (v12217 ^ v12195)
  t404 = (v12235 * v12184)
  t405 = (v12231 ^ v12242)
  t406 = concat(extract<63:8>(v12274), ((v12289 == 1) ? 0x1 : 0x0))
  t407 = (v12299 ^ v12297)
  t408 = (v12301 * v12297)
  t409 = (v12312 >> 0x3c)
  t410 = (v12321 >> 0x20)
  t411 = (v12323 >> (zext<64>(extract<7:0>(v12314)) & 0x3f))
  t412 = (v12330 ^ v12308)
  t413 = (v12337 * v12297)
  t414 = (v12344 ^ v12242)
  t415 = concat(0x388d3736aa2c57, ((v12363 == 1) ? 0x1 : 0x0))
  t416 = (v12373 ^ v12371)
  t417 = (v12375 * v12371)
  t418 = (v12386 >> 0x3c)
  t419 = (v12395 >> 0x20)
  t420 = (v12397 >> (zext<64>(extract<7:0>(v12388)) & 0x3f))
  t421 = (v12404 ^ v12382)
  t422 = (v12411 * v12371)
  t423 = (v12418 ^ v12242)
  t424 = concat(0xa7956d, ((v12437 == 1) ? 0x1 : 0x0))
  t425 = (v12447 ^ v12445)
  t426 = (v12449 * v12445)
  t427 = (v12460 >> 0x3c)
  t428 = (v12469 >> 0x20)
  t429 = (v12471 >> (zext<64>(extract<7:0>(v12462)) & 0x3f))
  t430 = (v12478 ^ v12456)
  t431 = (v12485 * v12445)
  t432 = (v12492 ^ v12242)
  t433 = (v12496 - v11937)
  t434 = (v12535 + v12527)
  t435 = (v12545 + v12547)
  t436 = zext<?>(v12602)
  t437 = concat(extract<63:8>(v12603), (((v12363 == 1) ? 0x1 : 0x0) & ((v12289 == 1) ? 0x1 : 0x0)))
  t438 = concat(extract<63:8>(v12603), ((((v12363 == 1) ? 0x1 : 0x0) & ((v12289 == 1) ? 0x1 : 0x0)) & ((v12437 == 1) ? 0x1 : 0x0)))
  t439 = zext<?>(v12620)
  t440 = (v12594 + v12647)
  t441 = (v12678 ^ v12676)
  t442 = (v12680 * v12676)
  t443 = (v12691 >> 0x3c)
  t444 = (v12700 >> 0x20)
  t445 = (v12702 >> (zext<64>(extract<7:0>(v12693)) & 0x3f))
  t446 = (v12709 ^ v12687)
  t447 = (v12716 * v12676)
  t448 = (v12140 ^ v12738)
  t449 = (v12740 * v12738)
  t450 = (v12751 >> 0x3c)
  t451 = (v12760 >> 0x20)
  t452 = (v12762 >> (zext<64>(extract<7:0>(v12753)) & 0x3f))
  t453 = (v12769 ^ v12747)
  t454 = (v12776 * v12738)
  t455 = (v12783 ^ v12723)
  t456 = (v12816 ^ v12798)
  t457 = (v12825 + v12818)
  t458 = zext<?>(v12835)
  t459 = zext<?>(v12840)
  t460 = zext<?>(v12850)
  t461 = zext<?>(v12853)
  t462 = (v12861 >> 0x17)
  t463 = zext<?>(v12870)
  t464 = zext<?>(v12873)
  t465 = concat(0x0, (((~(v12892) & ~(v12896)) == 1) ? 0x1 : 0x0))
  t466 = zext<?>(v12902)
  t467 = zext<?>(v12911)
  t468 = (v12912 << 0x17)
  t469 = (v12854 | v12924)
  t470 = (v12827 >> 0x2e)
  t471 = zext<?>(v12945)
  t472 = zext<?>(v12954)
  t473 = concat(0x0, (((~(v12971) & ~(v12975)) == 1) ? 0x1 : 0x0))
  t474 = concat(0x0, ((v12991 == 1) ? 0x1 : 0x0))
  t475 = zext<?>(v12995)
  t476 = zext<?>(v13003)
  t477 = zext<?>(v13011)
  t478 = (v13012 << 0x2e)
  t479 = (v12931 & v13027)
  t480 = (v13029 | v13020)
  t481 = (v13043 - v13045)
  t482 = concat(extract<63:8>(v12874), 0x0)
  t483 = zext<?>(v13259)
  t484 = concat(extract<63:8>(v13260), 0x0)
  t485 = concat(extract<63:8>(v13260), 0x1)
  t486 = zext<?>(v13346)
  t487 = concat(extract<63:8>(v13347), 0x0)
  t488 = concat(0x0, ((v12363 == 1) ? 0x1 : 0x0))
  t489 = concat(0x0, (((v12363 == 1) ? 0x1 : 0x0) & ((v12437 == 1) ? 0x1 : 0x0)))
  t490 = concat(0x0, ((((v12363 == 1) ? 0x1 : 0x0) & ((v12437 == 1) ? 0x1 : 0x0)) & ((v12289 == 1) ? 0x1 : 0x0)))
  t491 = zext<?>(v15627)
  t492 = -(v15779)
  t493 = -(v15822)
  t494 = (v15838 + v13036)
  t495 = (v15877 ^ v12798)
  t496 = (v15886 + v15879)
  t497 = zext<?>(v15896)
  t498 = zext<?>(v15901)
  t499 = zext<?>(v15909)
  t500 = zext<?>(v15918)
  t501 = zext<?>(v15923)
  t502 = (v15941 >> 0x16)
  t503 = zext<?>(v15950)
  t504 = zext<?>(v15969)
  t505 = zext<?>(v15977)
  t506 = (v15994 >> 0x17)
  t507 = zext<?>(v16003)
  t508 = concat(0x0, (((~(v16022) & ~(v16026)) == 1) ? 0x1 : 0x0))
  t509 = concat(0x0, (((~(v16039) & ~(v16043)) == 1) ? 0x1 : 0x0))
  t510 = zext<?>(v16047)
  t511 = zext<?>(v16058)
  t512 = zext<?>(v16067)
  t513 = (v16068 << 0x17)
  t514 = (v15978 | v16078)
  t515 = (v15888 >> 0x2d)
  t516 = zext<?>(v16110)
  t517 = zext<?>(v16120)
  t518 = zext<?>(v16128)
  t519 = (v16101 >> 0x2e)
  t520 = concat(0x0, (((~(v16159) & ~(v16163)) == 1) ? 0x1 : 0x0))
  t521 = zext<?>(v16167)
  t522 = concat(0x0, ((v16188 == 1) ? 0x1 : 0x0))
  t523 = zext<?>(v16192)
  t524 = zext<?>(v16200)
  t525 = concat(0x0, (((~(v16217) & ~(v16221)) == 1) ? 0x1 : 0x0))
  t526 = zext<?>(v16225)
  t527 = zext<?>(v16234)
  t528 = concat(0x0, ((v16255 == 1) ? 0x1 : 0x0))
  t529 = zext<?>(v16259)
  t530 = zext<?>(v16267)
  t531 = zext<?>(v16275)
  t532 = zext<?>(v16284)
  t533 = zext<?>(v16293)
  t534 = zext<?>(v16302)
  t535 = (v16085 & v16311)
  t536 = (v16303 << 0x2e)
  t537 = (v16313 - v16327)
  t538 = (v16329 + v16320)
  t539 = extract<63:56>(v2059)
  t540 = extract<55:48>(v2059)
  t541 = extract<47:40>(v2059)
  t542 = extract<39:32>(v2059)
  t543 = extract<31:24>(v2059)
  t544 = extract<23:16>(v2059)
  t545 = extract<15:8>(v2059)
  t546 = extract<63:56>(v2050)
  t547 = extract<55:48>(v2050)
  t548 = extract<47:40>(v2050)
  t549 = extract<39:32>(v2050)
  t550 = extract<31:24>(v2050)
  t551 = extract<23:16>(v2050)
  t552 = extract<15:8>(v2050)
  t553 = extract<63:56>(v2056)
  t554 = extract<55:48>(v2056)
  t555 = extract<47:40>(v2056)
  t556 = extract<39:32>(v2056)
  t557 = extract<31:24>(v2056)
  t558 = extract<23:16>(v2056)
  t559 = extract<15:8>(v2056)
  t560 = extract<63:56>(v2048)
  t561 = extract<55:48>(v2048)
  t562 = extract<47:40>(v2048)
  t563 = extract<39:32>(v2048)
  t564 = extract<31:24>(v2048)
  t565 = extract<23:16>(v2048)
  t566 = extract<15:8>(v2048)
  t567 = extract<63:56>(v2049)
  t568 = extract<55:48>(v2049)
  t569 = extract<47:40>(v2049)
  t570 = extract<39:32>(v2049)
  t571 = extract<31:24>(v2049)
  t572 = extract<23:16>(v2049)
  t573 = extract<15:8>(v2049)
  t574 = extract<63:56>(v2055)
  t575 = extract<55:48>(v2055)
  t576 = extract<47:40>(v2055)
  t577 = extract<39:32>(v2055)
  t578 = extract<31:24>(v2055)
  t579 = extract<23:16>(v2055)
  t580 = extract<15:8>(v2055)
  t581 = extract<63:56>(v2054)
  t582 = extract<55:48>(v2054)
  t583 = extract<47:40>(v2054)
  t584 = extract<39:32>(v2054)
  t585 = extract<31:24>(v2054)
  t586 = extract<23:16>(v2054)
  t587 = extract<15:8>(v2054)
  t588 = extract<63:56>(v2051)
  t589 = extract<55:48>(v2051)
  t590 = extract<47:40>(v2051)
  t591 = extract<39:32>(v2051)
  t592 = extract<31:24>(v2051)
  t593 = extract<23:16>(v2051)
  t594 = extract<15:8>(v2051)
  t595 = extract<63:56>(v2247)
  t596 = extract<55:48>(v2247)
  t597 = extract<47:40>(v2247)
  t598 = extract<39:32>(v2247)
  t599 = extract<31:24>(v2247)
  t600 = extract<23:16>(v2247)
  t601 = extract<15:8>(v2247)
  t602 = extract<63:56>(v2058)
  t603 = extract<55:48>(v2058)
  t604 = extract<47:40>(v2058)
  t605 = extract<39:32>(v2058)
  t606 = extract<31:24>(v2058)
  t607 = extract<23:16>(v2058)
  t608 = extract<15:8>(v2058)
  t609 = extract<63:56>(v2053)
  t610 = extract<55:48>(v2053)
  t611 = extract<47:40>(v2053)
  t612 = extract<39:32>(v2053)
  t613 = extract<31:24>(v2053)
  t614 = extract<23:16>(v2053)
  t615 = extract<15:8>(v2053)
  t616 = extract<63:56>(v2057)
  t617 = extract<55:48>(v2057)
  t618 = extract<47:40>(v2057)
  t619 = extract<39:32>(v2057)
  t620 = extract<31:24>(v2057)
  t621 = extract<23:16>(v2057)
  t622 = extract<15:8>(v2057)
  t623 = extract<63:56>(v3004)
  t624 = extract<55:48>(v3004)
  t625 = extract<47:40>(v3004)
  t626 = extract<39:32>(v3004)
  t627 = extract<31:24>(v3004)
  t628 = extract<23:16>(v3004)
  t629 = extract<15:8>(v3004)
  t630 = extract<63:56>(v3017)
  t631 = extract<55:48>(v3017)
  t632 = extract<47:40>(v3017)
  t633 = extract<39:32>(v3017)
  t634 = extract<31:24>(v3017)
  t635 = extract<23:16>(v3017)
  t636 = extract<15:8>(v3017)
  t637 = extract<63:56>(v3043)
  t638 = extract<55:48>(v3043)
  t639 = extract<47:40>(v3043)
  t640 = extract<39:32>(v3043)
  t641 = extract<31:24>(v3043)
  t642 = extract<23:16>(v3043)
  t643 = extract<15:8>(v3043)
  t644 = extract<63:56>(v3056)
  t645 = extract<55:48>(v3056)
  t646 = extract<47:40>(v3056)
  t647 = extract<39:32>(v3056)
  t648 = extract<31:24>(v3056)
  t649 = extract<23:16>(v3056)
  t650 = extract<15:8>(v3056)
  t651 = extract<63:56>(v3069)
  t652 = extract<55:48>(v3069)
  t653 = extract<47:40>(v3069)
  t654 = extract<39:32>(v3069)
  t655 = extract<31:24>(v3069)
  t656 = extract<23:16>(v3069)
  t657 = extract<15:8>(v3069)
  t658 = extract<63:56>(v3082)
  t659 = extract<55:48>(v3082)
  t660 = extract<47:40>(v3082)
  t661 = extract<39:32>(v3082)
  t662 = extract<31:24>(v3082)
  t663 = extract<23:16>(v3082)
  t664 = extract<15:8>(v3082)
  t665 = extract<63:56>(v3095)
  t666 = extract<55:48>(v3095)
  t667 = extract<47:40>(v3095)
  t668 = extract<39:32>(v3095)
  t669 = extract<31:24>(v3095)
  t670 = extract<23:16>(v3095)
  t671 = extract<15:8>(v3095)
  t672 = extract<63:56>(v3121)
  t673 = extract<55:48>(v3121)
  t674 = extract<47:40>(v3121)
  t675 = extract<39:32>(v3121)
  t676 = extract<31:24>(v3121)
  t677 = extract<23:16>(v3121)
  t678 = extract<15:8>(v3121)
  t679 = extract<63:56>(v3134)
  t680 = extract<55:48>(v3134)
  t681 = extract<47:40>(v3134)
  t682 = extract<39:32>(v3134)
  t683 = extract<31:24>(v3134)
  t684 = extract<23:16>(v3134)
  t685 = extract<15:8>(v3134)
  t686 = extract<63:56>(v3241)
  t687 = extract<55:48>(v3241)
  t688 = extract<47:40>(v3241)
  t689 = extract<39:32>(v3241)
  t690 = extract<31:24>(v3241)
  t691 = extract<23:16>(v3241)
  t692 = extract<15:8>(v3241)
  t693 = extract<31:0>(v2841)
  t694 = (v3685 - v3676)
  t695 = (extract<31:0>(v3694) + zext<?>(v3703))
  t696 = extract<63:56>(v4350)
  t697 = extract<55:48>(v4350)
  t698 = extract<47:40>(v4350)
  t699 = extract<39:32>(v4350)
  t700 = extract<31:24>(v4350)
  t701 = extract<23:16>(v4350)
  t702 = extract<15:8>(v4350)
  t703 = extract<63:56>(v4671)
  t704 = extract<55:48>(v4671)
  t705 = extract<47:40>(v4671)
  t706 = extract<39:32>(v4671)
  t707 = extract<31:24>(v4671)
  t708 = extract<23:16>(v4671)
  t709 = extract<15:8>(v4671)
  t710 = (v4766 - v4773)
  t711 = (extract<31:0>(v4802) & extract<31:0>(v4713))
  t712 = extract<63:56>(v4805)
  t713 = extract<55:48>(v4805)
  t714 = extract<47:40>(v4805)
  t715 = extract<39:32>(v4805)
  t716 = extract<31:24>(v4804)
  t717 = extract<23:16>(v4804)
  t718 = extract<15:8>(v4804)
  t719 = extract<63:56>(v5293)
  t720 = extract<55:48>(v5293)
  t721 = extract<47:40>(v5293)
  t722 = extract<39:32>(v5293)
  t723 = extract<31:24>(v5293)
  t724 = extract<23:16>(v5293)
  t725 = extract<15:8>(v5293)
  t726 = extract<63:56>(v5711)
  t727 = extract<55:48>(v5711)
  t728 = extract<47:40>(v5711)
  t729 = extract<39:32>(v5711)
  t730 = extract<31:24>(v5711)
  t731 = extract<23:16>(v5711)
  t732 = extract<15:8>(v5711)
  t733 = extract<31:0>(v5558)
  t734 = extract<63:56>(v6385)
  t735 = extract<55:48>(v6385)
  t736 = extract<47:40>(v6385)
  t737 = extract<39:32>(v6385)
  t738 = extract<31:24>(v6385)
  t739 = extract<23:16>(v6385)
  t740 = extract<15:8>(v6385)
  t741 = extract<63:56>(v6964)
  t742 = extract<55:48>(v6964)
  t743 = extract<47:40>(v6964)
  t744 = extract<39:32>(v6964)
  t745 = extract<31:24>(v6964)
  t746 = extract<23:16>(v6964)
  t747 = extract<15:8>(v6964)
  t748 = extract<63:56>(v6573)
  t749 = extract<55:48>(v6573)
  t750 = extract<47:40>(v6573)
  t751 = extract<39:32>(v6573)
  t752 = extract<31:24>(v6573)
  t753 = extract<23:16>(v6573)
  t754 = extract<15:8>(v6573)
  t755 = extract<63:56>(v6696)
  t756 = extract<55:48>(v6696)
  t757 = extract<47:40>(v6696)
  t758 = extract<39:32>(v6696)
  t759 = extract<31:24>(v6696)
  t760 = extract<23:16>(v6696)
  t761 = extract<15:8>(v6696)
  t762 = extract<63:56>(v6820)
  t763 = extract<55:48>(v6820)
  t764 = extract<47:40>(v6820)
  t765 = extract<39:32>(v6820)
  t766 = extract<31:24>(v6820)
  t767 = extract<23:16>(v6820)
  t768 = extract<15:8>(v6820)
  t769 = extract<63:56>(v6901)
  t770 = extract<55:48>(v6901)
  t771 = extract<47:40>(v6901)
  t772 = extract<39:32>(v6901)
  t773 = extract<31:24>(v6901)
  t774 = extract<23:16>(v6901)
  t775 = extract<15:8>(v6901)
  t776 = extract<63:56>(v7067)
  t777 = extract<55:48>(v7067)
  t778 = extract<47:40>(v7067)
  t779 = extract<39:32>(v7067)
  t780 = extract<31:24>(v7067)
  t781 = extract<23:16>(v7067)
  t782 = extract<15:8>(v7067)
  t783 = extract<63:56>(v7324)
  t784 = extract<55:48>(v7324)
  t785 = extract<47:40>(v7324)
  t786 = extract<39:32>(v7324)
  t787 = extract<31:24>(v7324)
  t788 = extract<23:16>(v7324)
  t789 = extract<15:8>(v7324)
  t790 = extract<63:56>(v7638)
  t791 = extract<55:48>(v7638)
  t792 = extract<47:40>(v7638)
  t793 = extract<39:32>(v7638)
  t794 = extract<31:24>(v7638)
  t795 = extract<23:16>(v7638)
  t796 = extract<15:8>(v7638)
  t797 = extract<63:56>(v7924)
  t798 = extract<55:48>(v7924)
  t799 = extract<47:40>(v7924)
  t800 = extract<39:32>(v7924)
  t801 = extract<31:24>(v7924)
  t802 = extract<23:16>(v7924)
  t803 = extract<15:8>(v7924)
  t804 = extract<63:56>(v7978)
  t805 = extract<55:48>(v7978)
  t806 = extract<47:40>(v7978)
  t807 = extract<39:32>(v7978)
  t808 = extract<31:24>(v7978)
  t809 = extract<23:16>(v7978)
  t810 = extract<15:8>(v7978)
  t811 = extract<63:56>(v7930)
  t812 = extract<55:48>(v7930)
  t813 = extract<47:40>(v7930)
  t814 = extract<39:32>(v7930)
  t815 = extract<31:24>(v7930)
  t816 = extract<23:16>(v7930)
  t817 = extract<15:8>(v7930)
  t818 = extract<63:56>(v8066)
  t819 = extract<55:48>(v8066)
  t820 = extract<47:40>(v8066)
  t821 = extract<39:32>(v8066)
  t822 = extract<31:24>(v8066)
  t823 = extract<23:16>(v8066)
  t824 = extract<15:8>(v8066)
  t825 = extract<63:56>(v7958)
  t826 = extract<55:48>(v7958)
  t827 = extract<47:40>(v7958)
  t828 = extract<39:32>(v7958)
  t829 = extract<31:24>(v7958)
  t830 = extract<23:16>(v7958)
  t831 = extract<15:8>(v7958)
  t832 = extract<63:56>(v7938)
  t833 = extract<55:48>(v7938)
  t834 = extract<47:40>(v7938)
  t835 = extract<39:32>(v7938)
  t836 = extract<31:24>(v7938)
  t837 = extract<23:16>(v7938)
  t838 = extract<15:8>(v7938)
  t839 = extract<63:56>(v7940)
  t840 = extract<55:48>(v7940)
  t841 = extract<47:40>(v7940)
  t842 = extract<39:32>(v7940)
  t843 = extract<31:24>(v7940)
  t844 = extract<23:16>(v7940)
  t845 = extract<15:8>(v7940)
  t846 = extract<63:56>(v7946)
  t847 = extract<55:48>(v7946)
  t848 = extract<47:40>(v7946)
  t849 = extract<39:32>(v7946)
  t850 = extract<31:24>(v7946)
  t851 = extract<23:16>(v7946)
  t852 = extract<15:8>(v7946)
  t853 = extract<63:56>(v7950)
  t854 = extract<55:48>(v7950)
  t855 = extract<47:40>(v7950)
  t856 = extract<39:32>(v7950)
  t857 = extract<31:24>(v7950)
  t858 = extract<23:16>(v7950)
  t859 = extract<15:8>(v7950)
  t860 = extract<63:56>(v8193)
  t861 = extract<55:48>(v8193)
  t862 = extract<47:40>(v8193)
  t863 = extract<39:32>(v8193)
  t864 = extract<31:24>(v8193)
  t865 = extract<23:16>(v8193)
  t866 = extract<15:8>(v8193)
  t867 = extract<63:56>(v7952)
  t868 = extract<55:48>(v7952)
  t869 = extract<47:40>(v7952)
  t870 = extract<39:32>(v7952)
  t871 = extract<31:24>(v7952)
  t872 = extract<23:16>(v7952)
  t873 = extract<15:8>(v7952)
  t874 = extract<63:56>(v8190)
  t875 = extract<55:48>(v8190)
  t876 = extract<47:40>(v8190)
  t877 = extract<39:32>(v8190)
  t878 = extract<31:24>(v8190)
  t879 = extract<23:16>(v8190)
  t880 = extract<15:8>(v8190)
  t881 = extract<63:56>(v7966)
  t882 = extract<55:48>(v7966)
  t883 = extract<47:40>(v7966)
  t884 = extract<39:32>(v7966)
  t885 = extract<31:24>(v7966)
  t886 = extract<23:16>(v7966)
  t887 = extract<15:8>(v7966)
  t888 = extract<63:56>(v7970)
  t889 = extract<55:48>(v7970)
  t890 = extract<47:40>(v7970)
  t891 = extract<39:32>(v7970)
  t892 = extract<31:24>(v7970)
  t893 = extract<23:16>(v7970)
  t894 = extract<15:8>(v7970)
  t895 = extract<63:56>(v8354)
  t896 = extract<55:48>(v8354)
  t897 = extract<47:40>(v8354)
  t898 = extract<39:32>(v8354)
  t899 = extract<31:24>(v8354)
  t900 = extract<23:16>(v8354)
  t901 = extract<15:8>(v8354)
  t902 = extract<63:56>(v7980)
  t903 = extract<55:48>(v7980)
  t904 = extract<47:40>(v7980)
  t905 = extract<39:32>(v7980)
  t906 = extract<31:24>(v7980)
  t907 = extract<23:16>(v7980)
  t908 = extract<15:8>(v7980)
  t909 = extract<63:56>(v8823)
  t910 = extract<55:48>(v8823)
  t911 = extract<47:40>(v8823)
  t912 = extract<39:32>(v8823)
  t913 = extract<31:24>(v8823)
  t914 = extract<23:16>(v8823)
  t915 = extract<15:8>(v8823)
  t916 = extract<63:56>(v8935)
  t917 = extract<55:48>(v8935)
  t918 = extract<47:40>(v8935)
  t919 = extract<39:32>(v8935)
  t920 = extract<31:24>(v8935)
  t921 = extract<23:16>(v8935)
  t922 = extract<15:8>(v8935)
  t923 = extract<63:56>(v8961)
  t924 = extract<55:48>(v8961)
  t925 = extract<47:40>(v8961)
  t926 = extract<39:32>(v8961)
  t927 = extract<31:24>(v8961)
  t928 = extract<23:16>(v8961)
  t929 = extract<15:8>(v8961)
  t930 = extract<63:56>(v8974)
  t931 = extract<55:48>(v8974)
  t932 = extract<47:40>(v8974)
  t933 = extract<39:32>(v8974)
  t934 = extract<31:24>(v8974)
  t935 = extract<23:16>(v8974)
  t936 = extract<15:8>(v8974)
  t937 = extract<63:56>(v8987)
  t938 = extract<55:48>(v8987)
  t939 = extract<47:40>(v8987)
  t940 = extract<39:32>(v8987)
  t941 = extract<31:24>(v8987)
  t942 = extract<23:16>(v8987)
  t943 = extract<15:8>(v8987)
  t944 = extract<63:56>(v9000)
  t945 = extract<55:48>(v9000)
  t946 = extract<47:40>(v9000)
  t947 = extract<39:32>(v9000)
  t948 = extract<31:24>(v9000)
  t949 = extract<23:16>(v9000)
  t950 = extract<15:8>(v9000)
  t951 = extract<63:56>(v9026)
  t952 = extract<55:48>(v9026)
  t953 = extract<47:40>(v9026)
  t954 = extract<39:32>(v9026)
  t955 = extract<31:24>(v9026)
  t956 = extract<23:16>(v9026)
  t957 = extract<15:8>(v9026)
  t958 = extract<63:56>(v9065)
  t959 = extract<55:48>(v9065)
  t960 = extract<47:40>(v9065)
  t961 = extract<39:32>(v9065)
  t962 = extract<31:24>(v9065)
  t963 = extract<23:16>(v9065)
  t964 = extract<15:8>(v9065)
  t965 = extract<31:0>(v9440)
  t966 = (v9444 & 0x7ffffc)
  t967 = extract<31:24>(v9447)
  t968 = extract<23:16>(v9447)
  t969 = extract<15:8>(v9447)
  t970 = (v9464 & 0x7fffff)
  t971 = extract<31:0>(v9499)
  t972 = (v9506 & 0x7fffff)
  t973 = (v9447 - v9469)
  t974 = extract<31:0>(v9532)
  t975 = extract<31:0>((v9535 + v9499))
  t976 = (v9543 & 0x7fffff)
  t977 = extract<31:0>(v9579)
  t978 = (v9509 - v9562)
  t979 = (v9534 & 0x7fffff)
  t980 = (extract<31:0>(v9626) & extract<31:0>(v9532))
  t981 = (v9628 | extract<31:0>(v9610))
  t982 = (v9636 + v9586)
  t983 = (v9932 & 0x7fffff)
  t984 = (v9447 - v9941)
  t985 = extract<31:0>(v9988)
  t986 = (extract<31:0>(v9499) + v9990)
  t987 = (v9999 & 0x7fffff)
  t988 = (v9509 - v10040)
  t989 = (v9990 & 0x7fffff)
  t990 = (extract<31:0>(v10079) & extract<31:0>(v9988))
  t991 = (v10081 | extract<31:0>(v10063))
  t992 = (v10089 + v10031)
  t993 = (extract<31:0>(v9065) * 0xcc9fa92d)
  t994 = extract<31:24>(v10164)
  t995 = extract<23:16>(v10164)
  t996 = extract<15:8>(v10164)
  t997 = (0x6729d0b9 * v10164)
  t998 = (v10176 + 0x2ac3b35e)
  t999 = (v10181 + 0xe50ff27)
  t1000 = (v10190 >> 0x18)
  t1001 = (v10190 >> 0x8)
  t1002 = (v10213 & 0xffff00)
  t1003 = (v10227 | v10201)
  t1004 = extract<63:56>(v10236)
  t1005 = extract<55:48>(v10236)
  t1006 = extract<47:40>(v10236)
  t1007 = extract<39:32>(v10236)
  t1008 = extract<31:24>(v10235)
  t1009 = extract<23:16>(v10235)
  t1010 = extract<15:8>(v10235)
  t1011 = (v10190 >> 0x16)
  t1012 = (v10291 & 0x3)
  t1013 = extract<63:56>(v10225)
  t1014 = extract<55:48>(v10225)
  t1015 = extract<47:40>(v10225)
  t1016 = extract<39:32>(v10225)
  t1017 = extract<31:24>(v10213)
  t1018 = extract<23:16>(v10213)
  t1019 = extract<15:8>(v10213)
  t1020 = extract<31:0>((v10300 + (v10225 * 0x4)))
  t1021 = (v10190 << 0xa)
  t1022 = (v10318 & 0x3ff)
  t1023 = (v10331 | v10323)
  t1024 = (v10190 >> 0x15)
  t1025 = (v10349 & 0x7)
  t1026 = extract<31:0>((v10358 + (v10225 * 0x8)))
  t1027 = (v10190 << 0xb)
  t1028 = (v10365 & 0x7ff)
  t1029 = (v10380 | v10370)
  t1030 = (v10235 & 0x3fff)
  t1031 = (v10339 & 0x3fff)
  t1032 = (v10339 << 0xe)
  t1033 = (v10559 | v10449)
  t1034 = extract<31:24>(v10190)
  t1035 = extract<23:16>(v10190)
  t1036 = extract<15:8>(v10190)
  t1037 = (v10190 >> 0x3)
  t1038 = (extract<7:0>(v10190) >> 0x4)
  t1039 = zext<?>(v10767)
  t1040 = (v10768 << 0x1c)
  t1041 = (v10567 & 0xfffffff)
  t1042 = (v10779 | v10771)
  t1043 = extract<31:24>(v10829)
  t1044 = extract<23:16>(v10829)
  t1045 = extract<15:8>(v10829)
  t1046 = extract<7:0>(v10829)
  t1047 = (v11124 - v11131)
  t1048 = (extract<31:0>(v11143) & extract<31:0>(v11071))
  t1049 = extract<63:56>(v11201)
  t1050 = extract<55:48>(v11201)
  t1051 = extract<47:40>(v11201)
  t1052 = extract<39:32>(v11201)
  t1053 = extract<31:24>(v11201)
  t1054 = extract<23:16>(v11201)
  t1055 = extract<15:8>(v11201)
  t1056 = extract<63:56>(v12039)
  t1057 = extract<55:48>(v12039)
  t1058 = extract<47:40>(v12039)
  t1059 = extract<39:32>(v12039)
  t1060 = extract<31:24>(v12039)
  t1061 = extract<23:16>(v12039)
  t1062 = extract<15:8>(v12039)
  t1063 = (v12274 - v12281)
  t1064 = (v12348 - v12355)
  t1065 = (v12422 - v12429)
  t1066 = extract<63:56>(v12549)
  t1067 = extract<55:48>(v12549)
  t1068 = extract<47:40>(v12549)
  t1069 = extract<39:32>(v12549)
  t1070 = extract<31:24>(v12549)
  t1071 = extract<23:16>(v12549)
  t1072 = extract<15:8>(v12549)
  t1073 = extract<31:0>(v12365)
  t1074 = ((((v12363 == 1) ? 0x1 : 0x0) & ((v12289 == 1) ? 0x1 : 0x0)) & ((v12437 == 1) ? 0x1 : 0x0))
  t1075 = zext<?>(v12619)
  t1076 = extract<63:56>(v12657)
  t1077 = extract<55:48>(v12657)
  t1078 = extract<47:40>(v12657)
  t1079 = extract<39:32>(v12657)
  t1080 = extract<31:24>(v12657)
  t1081 = extract<23:16>(v12657)
  t1082 = extract<15:8>(v12657)
  t1083 = extract<63:56>(v12723)
  t1084 = extract<55:48>(v12723)
  t1085 = extract<47:40>(v12723)
  t1086 = extract<39:32>(v12723)
  t1087 = extract<31:24>(v12723)
  t1088 = extract<23:16>(v12723)
  t1089 = extract<15:8>(v12723)
  t1090 = extract<63:56>(v12783)
  t1091 = extract<55:48>(v12783)
  t1092 = extract<47:40>(v12783)
  t1093 = extract<39:32>(v12783)
  t1094 = extract<31:24>(v12783)
  t1095 = extract<23:16>(v12783)
  t1096 = extract<15:8>(v12783)
  t1097 = extract<63:56>(v12798)
  t1098 = extract<55:48>(v12798)
  t1099 = extract<47:40>(v12798)
  t1100 = extract<39:32>(v12798)
  t1101 = extract<31:24>(v12798)
  t1102 = extract<23:16>(v12798)
  t1103 = extract<15:8>(v12798)
  t1104 = extract<31:0>(v12827)
  t1105 = (v12835 & 0x7fffff)
  t1106 = extract<31:0>((v12827 + v12848))
  t1107 = (v12850 & 0x7fffff)
  t1108 = extract<31:0>(v12863)
  t1109 = (v12870 & 0x7fffff)
  t1110 = (v12840 - v12853)
  t1111 = (0xfffe00 + extract<31:0>(v12898))
  t1112 = (extract<31:0>(v12863) + v12902)
  t1113 = (extract<31:0>(v12938) + 0x1)
  t1114 = (v12911 & 0x7fffff)
  t1115 = (v12873 - v12954)
  t1116 = (v12902 & 0x7fffff)
  t1117 = (extract<31:0>(v12993) & extract<31:0>(v12898))
  t1118 = (v12995 | extract<31:0>(v12977))
  t1119 = (v13003 + v12945)
  t1120 = extract<63:56>(v13059)
  t1121 = extract<55:48>(v13059)
  t1122 = extract<47:40>(v13059)
  t1123 = extract<39:32>(v13059)
  t1124 = extract<31:24>(v13059)
  t1125 = extract<23:16>(v13059)
  t1126 = extract<15:8>(v13059)
  t1127 = extract<31:0>(v13168)
  t1128 = extract<31:0>(v13334)
  t1129 = ((((v12363 == 1) ? 0x1 : 0x0) & ((v12437 == 1) ? 0x1 : 0x0)) & ((v12289 == 1) ? 0x1 : 0x0))
  t1130 = zext<?>(v15626)
  t1131 = extract<63:56>(v15795)
  t1132 = extract<55:48>(v15795)
  t1133 = extract<47:40>(v15795)
  t1134 = extract<39:32>(v15795)
  t1135 = extract<31:24>(v15795)
  t1136 = extract<23:16>(v15795)
  t1137 = extract<15:8>(v15795)
  t1138 = extract<63:56>(v15858)
  t1139 = extract<55:48>(v15858)
  t1140 = extract<47:40>(v15858)
  t1141 = extract<39:32>(v15858)
  t1142 = extract<31:24>(v15858)
  t1143 = extract<23:16>(v15858)
  t1144 = extract<15:8>(v15858)
  t1145 = extract<31:0>(v15888)
  t1146 = (v15896 & 0x400)
  t1147 = (v15901 + v15901)
  t1148 = extract<31:0>((v15888 + v15899))
  t1149 = (v15918 - v15909)
  t1150 = (0x1800000 & extract<31:0>(v15943))
  t1151 = (v15918 & 0x7fffff)
  t1152 = (v15923 & 0x7fffff)
  t1153 = extract<31:0>((v15996 + v15987))
  t1154 = (0x400 - v15969)
  t1155 = (v15977 - v15969)
  t1156 = (v16003 + extract<31:0>(v16028))
  t1157 = (v16047 - v15950)
  t1158 = (v16058 - extract<31:0>(v16045))
  t1159 = (0x3 & extract<31:0>(v16103))
  t1160 = (v16047 & 0x7fffff)
  t1161 = (v16067 & 0x7fffff)
  t1162 = (0x400000 - v16120)
  t1163 = (extract<31:0>(v15996) + extract<31:0>(v16028))
  t1164 = (v16167 & 0x7fffff)
  t1165 = (extract<31:0>(v16190) & extract<31:0>(v16028))
  t1166 = (v16192 | extract<31:0>(v16165))
  t1167 = (v16128 - v16120)
  t1168 = (v15950 + extract<31:0>(v16045))
  t1169 = -(v16225)
  t1170 = (v16234 & 0x7fffff)
  t1171 = (extract<31:0>(v16257) & extract<31:0>(v16045))
  t1172 = (v16259 | extract<31:0>(v16223))
  t1173 = (v16267 + v16110)
  t1174 = (extract<31:0>(v16143) + 0x1)
  t1175 = (v16284 + v16200)
  t1176 = (v16293 - v16275)
  t1177 = extract<63:56>(v16349)
  t1178 = extract<55:48>(v16349)
  t1179 = extract<47:40>(v16349)
  t1180 = extract<39:32>(v16349)
  t1181 = extract<31:24>(v16349)
  t1182 = extract<23:16>(v16349)
  t1183 = extract<15:8>(v16349)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814e750e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816d1914: mov rbp, rsp
    rbp = v2770;

    // 0x1816d191e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1816d1929: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1816d1931: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1816d1946: mov r9, rax
    r9 = v2811;

    // 0x1816d195d: setb r14b
    r14 = t1;

    // 0x1816d1977: mov r8, rcx
    r8 = v2864;

    // 0x1816d1988: mov rdi, rsi
    rdi = v2879;

    // 0x1816d198e: mov rcx, rdi
    rcx = v2883;

    // 0x1816d19a1: imul rax, r8
    rax = v2903;

    // 0x1816d19ee: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1816d19f7: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1816d1a03: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1816d1a0f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1816d1a1b: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1816d1a2a: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1816d1a36: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1816d1a45: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1816d1a60: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1816d1a6f: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1816d1a7e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1816d1ab2: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x1816d1ad3: mov rbx, r10
    rbx = v2807;

    // 0x1816d1ae6: add r8, rcx
    r8 = t2;

    // 0x1816d1b1b: mov r12, rbx
    r12 = v3222;

    // 0x1816d1b22: mov rax, r11
    rax = v3300;

    // 0x1816d1b29: mov r9, rdi
    r9 = v2883;

    // 0x1816d1b3c: mov r9d, r14d
    r9 = t3;

    // 0x1816d1b3f: or r9b, al
    r9 = t4;

    // 0x1816d1b46: imul r11, r9
    r11 = v3327;

    // 0x1816d1b6b: mov r11, rdi
    r11 = v2883;

    // 0x1816d1b7e: imul r14, r9
    r14 = v3392;

    // 0x1816d1ba3: mov r14, rdi
    r14 = v2883;

    // 0x1816d1bcd: imul r15, r9
    r15 = v3445;

    // 0x1816d1c2b: mov r15, qword ptr [rbp - 0x68]
    r15 = v3069;

    // 0x1816d1c2f: sub r11, r15
    r11 = t5;

    // 0x1816d1c32: add rsi, r11
    rsi = t6;

    // 0x1816d1c35: sub rsi, r8
    rsi = t7;

    // 0x1816d1c38: imul rsi, r9
    rsi = v3641;

    // 0x1816d1c58: mov rax, r15
    rax = v3623;

    // 0x1816d1c5b: and rax, r14
    rax = t8;

    // 0x1816d1c5e: lea r9, [r15 + 8]
    r9 = t9;

    // 0x1816d1c62: and r9, r14
    r9 = t10;

    // 0x1816d1c65: mov r14, r15
    r14 = v3623;

    // 0x1816d1c68: shr r14, 0x27
    r14 = t11;

    // 0x1816d1c6f: adc r14d, 0
    r14 = t12;

    // 0x1816d1c73: add r9, r11
    r9 = t13;

    // 0x1816d1c76: shl r14, 0x27
    r14 = t14;

    // 0x1816d1c7a: add r9, r14
    r9 = t15;

    // 0x1816d1c7d: sub r9, r8
    r9 = t16;

    // 0x1816d1c80: sub r9, rsi
    r9 = t17;

    // 0x1816d1c83: add r8, r15
    r8 = t18;

    // 0x1816d1c86: add r8, rsi
    r8 = t19;

    // 0x1816d1c8d: add r8, r9
    r8 = v3765;

    // 0x1816d1c9d: mov rsi, rdi
    rsi = v2883;

    // 0x1816d1cbe: add rax, r11
    rax = v3827;

    // 0x1816d1ccf: mov r15, r12
    r15 = v3298;

    // 0x1816d1cf6: mov rsi, rdi
    rsi = v2883;

    // 0x1816d1d10: add rax, r11
    rax = v3927;

    // 0x1816d1d24: mov rsi, rdi
    rsi = v2883;

    // 0x1816d1d3e: add rax, r11
    rax = v3987;

    // 0x1816d1d70: add r11, rsi
    r11 = v4045;

    // 0x1816d1da1: mov r12, qword ptr [rbp - 0x90]
    r12 = v2864;

    // 0x1816d1da8: imul r14, r12
    r14 = v4111;

    // 0x1816d1dcc: mov r10, qword ptr [rbp - 0x60]
    r10 = v3300;

    // 0x1816d1dd0: imul rdi, r10
    rdi = v4152;

    // 0x1816d1e02: add r14, r11
    r14 = v4209;

    // 0x1816d1e29: imul rdi, r12
    rdi = v4270;

    // 0x1816d1e2d: add rcx, qword ptr [rbp - 0xb0]
    rcx = t20;

    // 0x1816d1e34: sub rcx, rdi
    rcx = t21;

    // 0x1816d1e37: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3241;

    // 0x1816d1e3b: sub rsi, rdi
    rsi = t22;

    // 0x1816d1e41: imul rcx, r10
    rcx = v4290;

    // 0x1816d1e45: sub rsi, rcx
    rsi = t23;

    // 0x1816d1e48: add rdi, rcx
    rdi = t24;

    // 0x1816d1e55: add rcx, rdi
    rcx = t25;

    // 0x1816d1e5c: add rcx, rsi
    rcx = v4338;

    // 0x1816d1e6d: mov r9, qword ptr [rbp - 0x80]
    r9 = v3004;

    // 0x1816d1e71: mov rdx, r9
    rdx = v4371;

    // 0x1816d1e74: xor rdx, rax
    rdx = t26;

    // 0x1816d1e77: imul rdx, rax
    rdx = t27;

    // 0x1816d1e7b: mov rcx, rdx
    rcx = v4382;

    // 0x1816d1e7e: shr rcx, 0x3c
    rcx = t28;

    // 0x1816d1e82: mov rsi, rdx
    rsi = v4382;

    // 0x1816d1e85: shr rsi, 0x20
    rsi = t29;

    // 0x1816d1e89: shr rsi, cl
    rsi = t30;

    // 0x1816d1e8c: xor rsi, rdx
    rsi = t31;

    // 0x1816d1e8f: mov r10, rsi
    r10 = v4411;

    // 0x1816d1e9c: mov rdi, r9
    rdi = v4371;

    // 0x1816d1e9f: xor rdi, rsi
    rdi = t32;

    // 0x1816d1ea2: imul rdi, rsi
    rdi = t33;

    // 0x1816d1ea6: mov rcx, rdi
    rcx = v4431;

    // 0x1816d1ea9: shr rcx, 0x3c
    rcx = t34;

    // 0x1816d1ead: mov rdx, rdi
    rdx = v4431;

    // 0x1816d1eb0: shr rdx, 0x20
    rdx = t35;

    // 0x1816d1eb4: shr rdx, cl
    rdx = t36;

    // 0x1816d1eb7: imul r10, rax
    r10 = t37;

    // 0x1816d1ebb: xor rdx, rdi
    rdx = t38;

    // 0x1816d1ebe: imul rdx, rsi
    rdx = t39;

    // 0x1816d1ecc: mov rsi, r9
    rsi = v4371;

    // 0x1816d1ecf: xor rsi, rax
    rsi = t40;

    // 0x1816d1ed2: imul rsi, rax
    rsi = t41;

    // 0x1816d1ed6: mov rcx, rsi
    rcx = v4486;

    // 0x1816d1ed9: shr rcx, 0x3c
    rcx = t42;

    // 0x1816d1edd: mov rdi, rsi
    rdi = v4486;

    // 0x1816d1ee0: shr rdi, 0x20
    rdi = t43;

    // 0x1816d1ee4: shr rdi, cl
    rdi = t44;

    // 0x1816d1ee7: xor rdi, rsi
    rdi = t45;

    // 0x1816d1eea: imul rdi, rax
    rdi = t46;

    // 0x1816d1eee: xor rdi, rdx
    rdi = t47;

    // 0x1816d1efb: xor rax, rdi
    rax = t48;

    // 0x1816d1f08: mov rdi, r9
    rdi = v4371;

    // 0x1816d1f0b: xor rdi, rsi
    rdi = t49;

    // 0x1816d1f0e: imul rdi, rsi
    rdi = t50;

    // 0x1816d1f12: mov rcx, rdi
    rcx = v4553;

    // 0x1816d1f15: shr rcx, 0x3c
    rcx = t51;

    // 0x1816d1f19: mov r11, rdi
    r11 = v4553;

    // 0x1816d1f1c: shr r11, 0x20
    r11 = t52;

    // 0x1816d1f20: shr r11, cl
    r11 = t53;

    // 0x1816d1f23: xor r11, rdi
    r11 = t54;

    // 0x1816d1f26: imul r11, rsi
    r11 = t55;

    // 0x1816d1f2a: xor r11, rdx
    r11 = t56;

    // 0x1816d1f37: xor rcx, r11
    rcx = t57;

    // 0x1816d1f6a: mov rsi, r10
    rsi = v4460;

    // 0x1816d1f6d: xor rsi, rdx
    rsi = t58;

    // 0x1816d1f81: add rbx, rsi
    rbx = t59;

    // 0x1816d1f86: or rcx, rax
    rcx = t60;

    // 0x1816d1f89: sete sil
    rsi = t61;

    // 0x1816d1f97: mov rax, r9
    rax = v4371;

    // 0x1816d1f9a: xor rax, rdi
    rax = t62;

    // 0x1816d1f9d: imul rax, rdi
    rax = t63;

    // 0x1816d1fa1: mov rcx, rax
    rcx = v4726;

    // 0x1816d1fa4: shr rcx, 0x3c
    rcx = t64;

    // 0x1816d1fa8: mov r11, rax
    r11 = v4726;

    // 0x1816d1fab: shr r11, 0x20
    r11 = t65;

    // 0x1816d1faf: shr r11, cl
    r11 = t66;

    // 0x1816d1fb2: xor r11, rax
    r11 = t67;

    // 0x1816d1fb5: imul r11, rdi
    r11 = t68;

    // 0x1816d1fb9: xor r11, rdx
    r11 = t69;

    // 0x1816d1fc9: mov rax, qword ptr [rbp - 0xa8]
    rax = v3594;

    // 0x1816d1fd0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3463;

    // 0x1816d1fd7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3482;

    // 0x1816d1ff2: sete r9b
    r9 = t70;

    // 0x1816d1ff6: and r9d, esi
    r9 = t71;

    // 0x1816d200a: mov rsi, rcx
    rsi = v4798;

    // 0x1816d200d: mov rdx, rcx
    rdx = v4798;

    // 0x1816d2017: mov rcx, rsi
    rcx = v4836;

    // 0x1816d201e: mov rax, rsi
    rax = v4836;

    // 0x1816d2032: mov r8, rdx
    r8 = v4827;

    // 0x1816d2035: mov r11, rdx
    r11 = v4827;

    // 0x1816d203f: mov rcx, r8
    rcx = v4878;

    // 0x1816d2046: mov rdx, r8
    rdx = v4878;

    // 0x1816d205e: imul rbx, r9
    rbx = t72;

    // 0x1816d2076: sub rdi, rbx
    rdi = t73;

    // 0x1816d2079: imul rdi, rcx
    rdi = v4955;

    // 0x1816d20a9: mov rsi, r11
    rsi = v4869;

    // 0x1816d20b3: mov rcx, rsi
    rcx = v5023;

    // 0x1816d20ba: mov r8, rsi
    r8 = v5023;

    // 0x1816d20ce: mov r15, qword ptr [rbp - 0x58]
    r15 = v3875;

    // 0x1816d20d2: mov r10, qword ptr [rbp - 0x18]
    r10 = v3835;

    // 0x1816d210a: mov rsi, r11
    rsi = v4869;

    // 0x1816d211b: mov rcx, rsi
    rcx = v5135;

    // 0x1816d2122: mov r8, rsi
    r8 = v5135;

    // 0x1816d2136: mov r13, qword ptr [rbp - 0x28]
    r13 = v3935;

    // 0x1816d217a: mov r8, r11
    r8 = v4869;

    // 0x1816d2184: mov rcx, r8
    rcx = v5262;

    // 0x1816d218b: mov r9, r8
    r9 = v5262;

    // 0x1816d219f: mov r15, qword ptr [rbp - 0x38]
    r15 = v3095;

    // 0x1816d21a3: mov r11, qword ptr [rbp - 0x20]
    r11 = v3995;

    // 0x1816d21b9: add rdi, rbx
    rdi = t74;

    // 0x1816d21bc: mov rax, r9
    rax = v5319;

    // 0x1816d21bf: sub rax, rdi
    rax = t75;

    // 0x1816d21cc: add r13, rax
    r13 = t76;

    // 0x1816d21e8: mov r9, qword ptr [rbp - 0x88]
    r9 = v3147;

    // 0x1816d21ef: mov rsi, r9
    rsi = v5391;

    // 0x1816d21f2: xor rsi, rdx
    rsi = v5389;

    // 0x1816d21f9: mov rcx, rsi
    rcx = v5402;

    // 0x1816d2200: mov rax, rsi
    rax = v5402;

    // 0x1816d220a: add r13, rdi
    r13 = v5337;

    // 0x1816d221e: mov rsi, r9
    rsi = v5391;

    // 0x1816d2221: mov r10, r9
    r10 = v5391;

    // 0x1816d2224: xor rsi, rdx
    rsi = v5450;

    // 0x1816d222b: mov rcx, rsi
    rcx = v5463;

    // 0x1816d2232: mov rdi, rsi
    rdi = v5463;

    // 0x1816d2243: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3856;

    // 0x1816d2247: mov r9, qword ptr [rbp - 0x60]
    r9 = v3300;

    // 0x1816d2258: sub r12, r13
    r12 = t77;

    // 0x1816d2262: imul r12, rcx
    r12 = v5516;

    // 0x1816d2276: sete bl
    rbx = t78;

    // 0x1816d2286: mov rsi, r10
    rsi = v5454;

    // 0x1816d2289: mov r15, r10
    r15 = v5454;

    // 0x1816d228c: xor rsi, rdx
    rsi = v5564;

    // 0x1816d2293: mov rcx, rsi
    rcx = v5577;

    // 0x1816d229a: mov rdi, rsi
    rdi = v5577;

    // 0x1816d22ae: mov r8, qword ptr [rbp - 0x30]
    r8 = v4064;

    // 0x1816d22b2: mov r10, qword ptr [rbp - 0x50]
    r10 = v4650;

    // 0x1816d22e6: mov rsi, r15
    rsi = v5568;

    // 0x1816d22e9: xor rsi, rdx
    rsi = v5669;

    // 0x1816d22f0: mov rcx, rsi
    rcx = v5680;

    // 0x1816d22f7: mov rdi, rsi
    rdi = v5680;

    // 0x1816d230b: mov r8, qword ptr [rbp - 0x10]
    r8 = v4350;

    // 0x1816d231a: mov r14d, ebx
    r14 = t79;

    // 0x1816d231d: and r14b, r10b
    r14 = t80;

    // 0x1816d2320: and r14b, r9b
    r14 = t80;

    // 0x1816d2345: mov rsi, r15
    rsi = v5568;

    // 0x1816d2348: xor rsi, rdx
    rsi = v5785;

    // 0x1816d234f: mov rcx, rsi
    rcx = v5796;

    // 0x1816d2356: mov rdi, rsi
    rdi = v5796;

    // 0x1816d2371: mov rax, rdi
    rax = v5836;

    // 0x1816d2374: sub rax, r13
    rax = t81;

    // 0x1816d2377: sub rax, r12
    rax = t82;

    // 0x1816d2384: add r11, rax
    r11 = t83;

    // 0x1816d2391: mov r10, qword ptr [rbp - 0x68]
    r10 = v3069;

    // 0x1816d2395: mov rsi, r10
    rsi = v5884;

    // 0x1816d2398: xor rsi, rax
    rsi = t84;

    // 0x1816d239b: imul rsi, rax
    rsi = t85;

    // 0x1816d239f: mov rcx, rsi
    rcx = v5895;

    // 0x1816d23a2: shr rcx, 0x3c
    rcx = t86;

    // 0x1816d23a6: mov rdx, rsi
    rdx = v5895;

    // 0x1816d23a9: shr rdx, 0x20
    rdx = t87;

    // 0x1816d23ad: shr rdx, cl
    rdx = t88;

    // 0x1816d23ba: mov rbx, r10
    rbx = v5884;

    // 0x1816d23bd: xor rbx, r9
    rbx = t89;

    // 0x1816d23c0: imul rbx, r9
    rbx = t90;

    // 0x1816d23c4: mov rcx, rbx
    rcx = v5935;

    // 0x1816d23c7: shr rcx, 0x3c
    rcx = t91;

    // 0x1816d23cb: mov r15, rbx
    r15 = v5935;

    // 0x1816d23ce: shr r15, 0x20
    r15 = t92;

    // 0x1816d23d2: shr r15, cl
    r15 = t93;

    // 0x1816d23d5: xor rdx, rsi
    rdx = t94;

    // 0x1816d23d8: imul rdx, rax
    rdx = t95;

    // 0x1816d23dc: xor r15, rbx
    r15 = t96;

    // 0x1816d23df: imul r15, r9
    r15 = t97;

    // 0x1816d23e3: xor r15, rdx
    r15 = t98;

    // 0x1816d23f0: xor rax, r15
    rax = t99;

    // 0x1816d23fd: mov r9, r10
    r9 = v5884;

    // 0x1816d2400: xor r9, rsi
    r9 = t100;

    // 0x1816d2403: imul r9, rsi
    r9 = t101;

    // 0x1816d2407: mov rcx, r9
    rcx = v6013;

    // 0x1816d240a: shr rcx, 0x3c
    rcx = t102;

    // 0x1816d240e: mov rbx, r9
    rbx = v6013;

    // 0x1816d2411: shr rbx, 0x20
    rbx = t103;

    // 0x1816d2415: shr rbx, cl
    rbx = t104;

    // 0x1816d2418: xor rbx, r9
    rbx = t105;

    // 0x1816d241b: imul rbx, rsi
    rbx = t106;

    // 0x1816d241f: xor rbx, rdx
    rbx = t107;

    // 0x1816d242c: xor rsi, rbx
    rsi = t108;

    // 0x1816d2439: mov rbx, r10
    rbx = v5884;

    // 0x1816d243c: xor rbx, r9
    rbx = t109;

    // 0x1816d243f: imul rbx, r9
    rbx = t110;

    // 0x1816d2443: mov rcx, rbx
    rcx = v6080;

    // 0x1816d2446: shr rcx, 0x3c
    rcx = t111;

    // 0x1816d244a: mov r15, rbx
    r15 = v6080;

    // 0x1816d244d: shr r15, 0x20
    r15 = t112;

    // 0x1816d2451: shr r15, cl
    r15 = t113;

    // 0x1816d2454: or rsi, rax
    rsi = t114;

    // 0x1816d2457: xor r15, rbx
    r15 = t115;

    // 0x1816d245a: imul r15, r9
    r15 = t116;

    // 0x1816d245e: xor r15, rdx
    r15 = t117;

    // 0x1816d246b: xor rcx, r15
    rcx = t118;

    // 0x1816d247d: mov r14, qword ptr [rbp - 0x48]
    r14 = v3856;

    // 0x1816d2484: mov r10, qword ptr [rbp - 0x78]
    r10 = v3670;

    // 0x1816d248b: lea r15, [r12 + r11]
    r15 = v5537;

    // 0x1816d248f: add r15, r13
    r15 = t119;

    // 0x1816d249c: sub rax, r15
    rax = t120;

    // 0x1816d24ac: or rcx, rsi
    rcx = t121;

    // 0x1816d24af: sete dil
    rdi = t122;

    // 0x1816d24bd: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3069;

    // 0x1816d24c1: mov r9, rsi
    r9 = v6235;

    // 0x1816d24c4: xor r9, r8
    r9 = t123;

    // 0x1816d24c7: imul r9, r8
    r9 = t124;

    // 0x1816d24cb: mov rcx, r9
    rcx = v6246;

    // 0x1816d24ce: shr rcx, 0x3c
    rcx = t125;

    // 0x1816d24d2: mov rbx, r9
    rbx = v6246;

    // 0x1816d24d5: shr rbx, 0x20
    rbx = t126;

    // 0x1816d24d9: shr rbx, cl
    rbx = t127;

    // 0x1816d24dc: xor rbx, r9
    rbx = t128;

    // 0x1816d24df: imul rbx, r8
    rbx = t129;

    // 0x1816d24e3: xor rbx, rdx
    rbx = t130;

    // 0x1816d24e6: sub rbx, r13
    rbx = t131;

    // 0x1816d24e9: sub rbx, r12
    rbx = t132;

    // 0x1816d24ec: sub rbx, r11
    rbx = v6301;

    // 0x1816d24ef: sub rbx, rax
    rbx = v6309;

    // 0x1816d24fc: add rcx, rbx
    rcx = t133;

    // 0x1816d24ff: add r15, qword ptr [rbp - 0xa0]
    r15 = t134;

    // 0x1816d2506: add r15, rax
    r15 = v6335;

    // 0x1816d2513: add rax, r15
    rax = t135;

    // 0x1816d251d: mov r8, rdi
    r8 = v6361;

    // 0x1816d2527: add rax, rcx
    rax = v6353;

    // 0x1816d252e: mov rdx, rsi
    rdx = v6235;

    // 0x1816d2531: mov r15, rsi
    r15 = v6235;

    // 0x1816d2534: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3017;

    // 0x1816d253b: sub rdx, rsi
    rdx = t136;

    // 0x1816d253e: mov r10, qword ptr [rbp - 0x38]
    r10 = v5367;

    // 0x1816d2542: or r10, qword ptr [rbp - 0x40]
    r10 = v4935;

    // 0x1816d2546: imul rdx, r10
    rdx = v6410;

    // 0x1816d254a: mov r11, r14
    r11 = v6167;

    // 0x1816d2554: add rdx, rsi
    rdx = t137;

    // 0x1816d2557: and rsi, 0xffffffffffffff00
    rsi = t138;

    // 0x1816d2561: or rax, rsi
    rax = t139;

    // 0x1816d256e: imul rsi, rax
    rsi = t140;

    // 0x1816d2572: sub rax, rdx
    rax = t141;

    // 0x1816d2575: mov r13, qword ptr [rbp - 0x20]
    r13 = v5524;

    // 0x1816d2579: imul rax, r13
    rax = v6480;

    // 0x1816d257d: sub rsi, rdx
    rsi = t142;

    // 0x1816d2580: sub rsi, rax
    rsi = t143;

    // 0x1816d2583: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3108;

    // 0x1816d258a: mov rdi, rbx
    rdi = v6510;

    // 0x1816d258d: sub rdi, rdx
    rdi = t144;

    // 0x1816d2590: sub rdi, rax
    rdi = t145;

    // 0x1816d2593: add rax, rdx
    rax = t146;

    // 0x1816d2596: mov r12, qword ptr [rbp - 0x18]
    r12 = v6145;

    // 0x1816d259e: sub rdi, rsi
    rdi = v6522;

    // 0x1816d25a1: add rax, rsi
    rax = v6530;

    // 0x1816d25a4: mov r14, r8
    r14 = v6372;

    // 0x1816d25a7: or r14, qword ptr [rbp - 0x10]
    r14 = v6200;

    // 0x1816d25af: add rax, rdi
    rax = v6552;

    // 0x1816d25b2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3043;

    // 0x1816d25b9: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4869;

    // 0x1816d25c0: sub rdx, rcx
    rdx = t147;

    // 0x1816d25c3: mov rsi, r10
    rsi = v6420;

    // 0x1816d25c6: imul rsi, rdx
    rsi = v6585;

    // 0x1816d25d7: add rcx, rsi
    rcx = t148;

    // 0x1816d25da: sub rdi, rcx
    rdi = t149;

    // 0x1816d25e7: add r8, rdi
    r8 = t150;

    // 0x1816d25ea: imul r8, r13
    r8 = v6626;

    // 0x1816d25ee: add rcx, r8
    rcx = t151;

    // 0x1816d25f1: add r8, rsi
    r8 = t152;

    // 0x1816d25f4: sub rdx, r8
    rdx = t153;

    // 0x1816d2601: sub rsi, rcx
    rsi = t154;

    // 0x1816d2608: sub rdx, rsi
    rdx = v6654;

    // 0x1816d260b: add rsi, rcx
    rsi = v6638;

    // 0x1816d2612: add rsi, rdx
    rsi = v6684;

    // 0x1816d2615: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3056;

    // 0x1816d261c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3463;

    // 0x1816d2623: sub rdi, rcx
    rdi = t155;

    // 0x1816d2626: imul rdi, r10
    rdi = v6708;

    // 0x1816d262a: add rdi, rcx
    rdi = t156;

    // 0x1816d262d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3004;

    // 0x1816d2631: mov r9, rcx
    r9 = v6728;

    // 0x1816d2634: sub r9, rdi
    r9 = t157;

    // 0x1816d2637: mov r11, rdi
    r11 = v6720;

    // 0x1816d263a: imul r9, r13
    r9 = v6732;

    // 0x1816d2648: imul rdi, rcx
    rdi = t158;

    // 0x1816d264c: sub rdi, r11
    rdi = t159;

    // 0x1816d264f: sub rdi, r9
    rdi = t160;

    // 0x1816d2652: mov r8, r15
    r8 = v6406;

    // 0x1816d2655: sub r8, r11
    r8 = t161;

    // 0x1816d2658: sub r8, r9
    r8 = t162;

    // 0x1816d265b: add r9, r11
    r9 = t163;

    // 0x1816d265e: mov r11, r12
    r11 = v6538;

    // 0x1816d2665: sub r8, rdi
    r8 = v6778;

    // 0x1816d2668: add r9, rdi
    r9 = v6786;

    // 0x1816d266f: add r9, r8
    r9 = v6808;

    // 0x1816d2672: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3082;

    // 0x1816d2679: sub rcx, rdi
    rcx = t164;

    // 0x1816d267c: imul rcx, r10
    rcx = v6830;

    // 0x1816d2680: add rcx, rdi
    rcx = t165;

    // 0x1816d2683: or r11, r13
    r11 = v6488;

    // 0x1816d2686: mov rdx, rbx
    rdx = v6510;

    // 0x1816d2689: sub rdx, rcx
    rdx = t166;

    // 0x1816d268c: imul rdx, r11
    rdx = v6859;

    // 0x1816d2690: mov r8, qword ptr [rbp - 0x140]
    r8 = v3134;

    // 0x1816d2697: sub r8, rcx
    r8 = t167;

    // 0x1816d269a: sub r8, rdx
    r8 = t168;

    // 0x1816d269d: add rdx, rcx
    rdx = t169;

    // 0x1816d26a4: add rdx, r8
    rdx = v6889;

    // 0x1816d26a7: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3121;

    // 0x1816d26ae: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4242;

    // 0x1816d26b5: sub r8, rcx
    r8 = t170;

    // 0x1816d26c2: add rdi, r8
    rdi = t171;

    // 0x1816d26c5: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5222;

    // 0x1816d26d3: mov r8, qword ptr [rbp - 0x48]
    r8 = v3856;

    // 0x1816d26ea: mov r15, qword ptr [rbp - 0x148]
    r15 = v2673;

    // 0x1816d26f1: mov r13, qword ptr [rbp - 0x28]
    r13 = v6385;

    // 0x1816d270e: setne al
    rax = t172;

    // 0x1816d2711: or al, r8b
    rax = t172;

    // 0x1816d2714: and al, bl
    rax = t173;

    // 0x1816d2716: or r11, r14
    r11 = v6850;

    // 0x1816d271c: or r11, rax
    r11 = v7037;

    // 0x1816d271f: imul r11, rdi
    r11 = v6923;

    // 0x1816d2730: add rax, r11
    rax = t174;

    // 0x1816d2759: mov r8, qword ptr [rbp - 0x108]
    r8 = v2805;

    // 0x1816d2779: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v4805;

    // 0x1816d2780: imul rax, rbx
    rax = t175;

    // 0x1816d2784: sub r8, rax
    r8 = t176;

    // 0x1816d2791: add rsi, r8
    rsi = t177;

    // 0x1816d2794: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3594;

    // 0x1816d279b: add rcx, rsi
    rcx = v7140;

    // 0x1816d279e: imul rcx, r10
    rcx = v7150;

    // 0x1816d27a2: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4629;

    // 0x1816d27a9: add rdx, r8
    rdx = t178;

    // 0x1816d27ac: sub rdx, rcx
    rdx = t179;

    // 0x1816d27af: mov r10, rcx
    r10 = v7158;

    // 0x1816d27bc: add rcx, rdx
    rcx = t180;

    // 0x1816d27c9: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3030;

    // 0x1816d27d4: add rdi, r8
    rdi = t181;

    // 0x1816d27d7: mov r13, qword ptr [rbp - 0x20]
    r13 = v5524;

    // 0x1816d27db: imul rcx, r13
    rcx = v7184;

    // 0x1816d27df: sub rdi, r10
    rdi = t182;

    // 0x1816d27e2: sub rdi, rcx
    rdi = t183;

    // 0x1816d27ef: add r8, rdi
    r8 = t184;

    // 0x1816d27f2: add rsi, qword ptr [rbp - 0x88]
    rsi = v7140;

    // 0x1816d27f9: mov r11, qword ptr [rbp - 0x18]
    r11 = v6145;

    // 0x1816d2801: sub rsi, r10
    rsi = t185;

    // 0x1816d2804: sub rsi, rcx
    rsi = t186;

    // 0x1816d2807: sub rsi, r8
    rsi = v7262;

    // 0x1816d280e: add rax, r9
    rax = t187;

    // 0x1816d2811: add rax, r10
    rax = t188;

    // 0x1816d2814: add rax, rcx
    rax = t189;

    // 0x1816d2817: add rax, r8
    rax = v7298;

    // 0x1816d2824: add rcx, rax
    rcx = t190;

    // 0x1816d2827: add rcx, rsi
    rcx = v7316;

    // 0x1816d2831: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3173;

    // 0x1816d2849: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3160;

    // 0x1816d2863: mov rax, qword ptr [rbp - 0x90]
    rax = v2864;

    // 0x1816d286a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3670;

    // 0x1816d2870: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3300;

    // 0x1816d28a4: mov r14, qword ptr [rbp - 0xc8]
    r14 = v6361;

    // 0x1816d28b3: mov rax, rcx
    rax = v7482;

    // 0x1816d28b6: mul rdx
    rax = v7367;

    // 0x1816d28b9: imul rsi, rcx
    rsi = v7375;

    // 0x1816d28bd: add rdx, rsi
    rdx = v7496;

    // 0x1816d28e6: add rax, qword ptr [rbp - 0x110]
    rax = t191;

    // 0x1816d28ed: imul rax, rbx
    rax = t192;

    // 0x1816d28f1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5836;

    // 0x1816d28f8: sub rdx, rax
    rdx = t193;

    // 0x1816d28fb: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2792;

    // 0x1816d2902: add rax, rsi
    rax = t194;

    // 0x1816d290f: sub rcx, rax
    rcx = t195;

    // 0x1816d2912: mov r8, qword ptr [rbp - 0x38]
    r8 = v5367;

    // 0x1816d291a: sub rdx, rcx
    rdx = v7562;

    // 0x1816d291d: mov r9, rdx
    r9 = v7596;

    // 0x1816d292a: add rdx, r9
    rdx = t196;

    // 0x1816d292d: add rcx, rax
    rcx = v7572;

    // 0x1816d293a: add rax, rcx
    rax = t197;

    // 0x1816d2941: add rax, rdx
    rax = v7626;

    // 0x1816d296d: imul rax, rbx
    rax = t198;

    // 0x1816d297b: imul rdx, rbx
    rdx = t199;

    // 0x1816d2989: add rcx, rdx
    rcx = t200;

    // 0x1816d298c: imul rcx, qword ptr [rbp - 0x40]
    rcx = v7700;

    // 0x1816d2991: sub rdx, rcx
    rdx = t201;

    // 0x1816d299e: add rsi, rdx
    rsi = t202;

    // 0x1816d29a5: sub rdx, rsi
    rdx = v7712;

    // 0x1816d29b2: add rdi, rdx
    rdi = t203;

    // 0x1816d29b5: imul rdi, r13
    rdi = v7744;

    // 0x1816d29b9: sub rdx, rdi
    rdx = t204;

    // 0x1816d29c6: add r8, rdx
    r8 = t205;

    // 0x1816d29cd: sub rdx, r8
    rdx = v7756;

    // 0x1816d29da: add r9, rdx
    r9 = t206;

    // 0x1816d29e2: sub rdx, r9
    rdx = v7778;

    // 0x1816d29ef: add r10, rdx
    r10 = t207;

    // 0x1816d29f6: add rax, r12
    rax = t208;

    // 0x1816d29f9: add rax, rcx
    rax = t209;

    // 0x1816d29fc: add rax, rsi
    rax = v7830;

    // 0x1816d29ff: add rax, rdi
    rax = t210;

    // 0x1816d2a02: add rax, r8
    rax = v7846;

    // 0x1816d2a05: add rax, r9
    rax = v7854;

    // 0x1816d2a08: add rax, r10
    rax = v7862;

    // 0x1816d2a15: add rcx, rax
    rcx = t211;

    // 0x1816d2a18: add rcx, qword ptr [rbp - 0x28]
    rcx = t212;

    // 0x1816d2a1c: mov r12, r15
    r12 = v6962;

    // 0x1816d2a26: pop rbp
    rbp = v2057;

    // 0x1803cad30: mov rsp, r12
    rsp = v7896;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6573;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6696;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6820;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6901;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7067;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7324;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390143: pop rax
    rax = v7978;

    // 0x18039025e: pop rbx
    rbx = v7958;

    // 0x18039025f: pop rax
    rax = v8066;

    // 0x1803901b4: pop rax
    rax = v8193;

    // 0x1801103d7: mov rax, qword ptr [r12]
    rax = v8620;

    // 0x181531809: mov rbp, rsp
    rbp = v8713;

    // 0x18153180c: sub rsp, 0x2b0
    rsp = 0x7fff001feb70;

    // 0x181531813: mov rax, qword ptr [r12]
    rax = v8653;

    // 0x18153181e: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v8341;

    // 0x181531826: mov r9, qword ptr [r12 + 0x198]
    r9 = v8674;

    // 0x181531842: mov r13, r10
    r13 = v8761;

    // 0x181531848: mov rcx, r13
    rcx = v8765;

    // 0x181531872: mov rcx, qword ptr [r12 + 8]
    rcx = v7924;

    // 0x1815318af: imul rdx, rcx
    rdx = v8785;

    // 0x1815318b3: mov rsi, rcx
    rsi = v8885;

    // 0x1815318ce: mov rcx, qword ptr [r12 + 0x38]
    rcx = v7930;

    // 0x1815318d7: mov rcx, qword ptr [r12 + 0x50]
    rcx = v8177;

    // 0x1815318e3: mov r8, qword ptr [r12 + 0x78]
    r8 = v7938;

    // 0x1815318ef: mov rcx, qword ptr [r12 + 0x80]
    rcx = v7940;

    // 0x1815318fb: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v7950;

    // 0x18153190a: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v7952;

    // 0x181531919: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7960;

    // 0x181531925: mov rcx, qword ptr [r12 + 0x120]
    rcx = v7966;

    // 0x181531952: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8354;

    // 0x18153197f: mov rcx, qword ptr [r12 + 0x190]
    rcx = v7984;

    // 0x181531998: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x1815319aa: mov rcx, r13
    rcx = v8765;

    // 0x1815319bd: imul rdx, rsi
    rdx = v9142;

    // 0x1815319c1: mov r14, rsi
    r14 = v8891;

    // 0x1815319e0: mov r11, r9
    r11 = v8750;

    // 0x1815319ed: mov r9, rdx
    r9 = v9213;

    // 0x181531a17: mov rsi, rdi
    rsi = v8748;

    // 0x181531a1a: mov rbx, rdi
    rbx = v8748;

    // 0x181531a36: mov rdi, rcx
    rdi = v9306;

    // 0x181531a40: mov rsi, rbx
    rsi = v9258;

    // 0x181531a9b: imul r15, r14
    r15 = v9432;

    // 0x181531aa9: imul r10, r8
    r10 = t213;

    // 0x181531aad: mov eax, r10d
    rax = t214;

    // 0x181531ab0: and eax, 0x7ffffc
    rax = t215;

    // 0x181531ab5: mov r8d, eax
    r8 = t215;

    // 0x181531abe: lea ecx, [rsi + r10]
    rcx = t216;

    // 0x181531ac7: and ecx, eax
    rcx = t217;

    // 0x181531ad0: mov r12, rsi
    r12 = v9411;

    // 0x181531ad7: mov r14, r10
    r14 = v9440;

    // 0x181531ada: shr r14, 0x17
    r14 = t218;

    // 0x181531ade: mov ebx, r14d
    rbx = t219;

    // 0x181531ae1: and ebx, eax
    rbx = t220;

    // 0x181531ae8: seta dil
    rdi = t221;

    // 0x181531aec: add r12d, edi
    r12 = t222;

    // 0x181531aef: lea r8d, [r12 + r14]
    r8 = t223;

    // 0x181531af3: mov edx, r8d
    rdx = t223;

    // 0x181531af6: shl r8, 0x17
    r8 = t224;

    // 0x181531afa: or rcx, r8
    rcx = t225;

    // 0x181531afd: and edx, eax
    rdx = t226;

    // 0x181531b03: mov r8, r10
    r8 = v9440;

    // 0x181531b06: shr r8, 0x2e
    r8 = t227;

    // 0x181531b0a: add esi, r8d
    rsi = t228;

    // 0x181531b11: seta al
    rax = t229;

    // 0x181531b1d: sete dl
    rdx = t230;

    // 0x181531b20: and edx, edi
    rdx = t231;

    // 0x181531b22: or edx, eax
    rdx = t232;

    // 0x181531b24: add edx, esi
    rdx = t233;

    // 0x181531b30: and rcx, r12
    rcx = t234;

    // 0x181531b33: mov rax, qword ptr [rbp - 0x60]
    rax = v8748;

    // 0x181531b3d: add r11, rcx
    r11 = t235;

    // 0x181531b40: shl rdx, 0x2e
    rdx = t236;

    // 0x181531b44: add r11, rdx
    r11 = t237;

    // 0x181531b4a: mov rdx, rax
    rdx = v9662;

    // 0x181531b50: mov rdi, qword ptr [rbp - 8]
    rdi = v9213;

    // 0x181531b58: add r9, r11
    r9 = v9713;

    // 0x181531b77: mov r9, qword ptr [rbp - 0x110]
    r9 = v8750;

    // 0x181531b91: imul rcx, qword ptr [rbp - 0xe8]
    rcx = v9771;

    // 0x181531ba9: movdqu xmm1, xmmword ptr [rcx + rax]
    zmm1 = 0x0;

    // 0x181531bc6: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9271;

    // 0x181531bcf: mov rsi, rcx
    rsi = v9835;

    // 0x181531bf1: mov r11, r12
    r11 = v9653;

    // 0x181531c08: mov r12, rdi
    r12 = v9721;

    // 0x181531c0f: add r10d, eax
    r10 = t238;

    // 0x181531c12: and r10d, r13d
    r10 = t239;

    // 0x181531c1a: mov rcx, rax
    rcx = v9930;

    // 0x181531c1d: mov rsi, rax
    rsi = v9930;

    // 0x181531c34: seta al
    rax = t240;

    // 0x181531c37: add ecx, eax
    rcx = t241;

    // 0x181531c39: add r14d, ecx
    r14 = t242;

    // 0x181531c3c: mov edx, r14d
    rdx = t242;

    // 0x181531c3f: shl r14, 0x17
    r14 = t243;

    // 0x181531c43: or r10, r14
    r10 = t244;

    // 0x181531c4a: add esi, r8d
    rsi = t245;

    // 0x181531c4d: and edx, edi
    rdx = t246;

    // 0x181531c53: seta dil
    rdi = t247;

    // 0x181531c5f: sete dl
    rdx = t248;

    // 0x181531c62: and edx, eax
    rdx = t249;

    // 0x181531c64: or edx, edi
    rdx = t250;

    // 0x181531c66: add edx, esi
    rdx = t251;

    // 0x181531c68: shl rdx, 0x2e
    rdx = t252;

    // 0x181531c6c: and r10, r11
    r10 = t253;

    // 0x181531c6f: sub r10, r15
    r10 = t254;

    // 0x181531c72: add r10, rdx
    r10 = t255;

    // 0x181531c80: mov r14, r9
    r14 = v9752;

    // 0x181531c8f: imul edx, dword ptr [rbp - 0x190], 0xcc9fa92d
    rdx = t256;

    // 0x181531c9f: imul ecx, edx
    rcx = t257;

    // 0x181531ca2: add ecx, eax
    rcx = t258;

    // 0x181531ca4: add ecx, 0xe50ff27
    rcx = t259;

    // 0x181531caa: mov eax, ecx
    rax = t259;

    // 0x181531cac: shr eax, 0x18
    rax = t260;

    // 0x181531caf: mov edx, ecx
    rdx = t259;

    // 0x181531cb1: mov r11d, ecx
    r11 = t259;

    // 0x181531cb4: shr edx, 8
    rdx = t261;

    // 0x181531cbc: mov esi, edx
    rsi = t261;

    // 0x181531cbe: mov rdi, rdx
    rdi = v10214;

    // 0x181531cc1: and esi, ecx
    rsi = t262;

    // 0x181531cc3: or esi, eax
    rsi = t263;

    // 0x181531cc5: mov edx, esi
    rdx = t263;

    // 0x181531cc7: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9737;

    // 0x181531ccf: lea ecx, [rsi + rbx]
    rcx = t263;

    // 0x181531cd2: mov r9, rbx
    r9 = v10245;

    // 0x181531cd5: mov r8, rsi
    r8 = v10236;

    // 0x181531cdf: mov eax, ecx
    rax = t263;

    // 0x181531ce1: sub ecx, edx
    rcx = t263;

    // 0x181531ce3: mov edx, r11d
    rdx = t259;

    // 0x181531ce6: shr edx, 0x16
    rdx = t264;

    // 0x181531ce9: and edx, 3
    rdx = t265;

    // 0x181531cf3: lea ebx, [rdx + rdi*4]
    rbx = t266;

    // 0x181531cf6: mov edx, r11d
    rdx = t259;

    // 0x181531cf9: shl edx, 0xa
    rdx = t267;

    // 0x181531cfc: and ebx, 0x3ff
    rbx = t268;

    // 0x181531d02: or ebx, edx
    rbx = t269;

    // 0x181531d04: mov edx, r11d
    rdx = t259;

    // 0x181531d07: shr edx, 0x15
    rdx = t270;

    // 0x181531d0a: and edx, 7
    rdx = t271;

    // 0x181531d0d: lea edx, [rdx + rdi*8]
    rdx = t272;

    // 0x181531d10: mov esi, r11d
    rsi = t259;

    // 0x181531d13: shl esi, 0xb
    rsi = t273;

    // 0x181531d1b: and edx, edi
    rdx = t274;

    // 0x181531d1d: or edx, esi
    rdx = t275;

    // 0x181531d1f: mov r15, r9
    r15 = v10264;

    // 0x181531d3a: mov edi, r8d
    rdi = t263;

    // 0x181531d3d: and edi, esi
    rdi = t276;

    // 0x181531d3f: and eax, esi
    rax = t277;

    // 0x181531d41: and ecx, esi
    rcx = t278;

    // 0x181531d43: mov r13, r9
    r13 = v10264;

    // 0x181531d4a: mov r8d, ebx
    r8 = t269;

    // 0x181531d4d: and r8d, esi
    r8 = t279;

    // 0x181531d50: add ebx, r9d
    rbx = t269;

    // 0x181531d53: mov r12, r9
    r12 = v10459;

    // 0x181531d6f: add ebx, esi
    rbx = t269;

    // 0x181531d71: mov r9d, ebx
    r9 = t269;

    // 0x181531d74: sub ebx, edx
    rbx = t269;

    // 0x181531d76: sub ebx, edi
    rbx = t269;

    // 0x181531d78: mov r10d, ebx
    r10 = t269;

    // 0x181531d7b: shl ebx, 0xe
    rbx = t280;

    // 0x181531d7e: or ebx, ecx
    rbx = t281;

    // 0x181531d80: mov r15d, ebx
    r15 = t281;

    // 0x181531d88: and r9d, eax
    r9 = t282;

    // 0x181531d8b: and r10d, eax
    r10 = t283;

    // 0x181531d9b: mov eax, r11d
    rax = t259;

    // 0x181531d9e: shr al, 4
    rax = t284;

    // 0x181531daa: shr r11d, 3
    r11 = t285;

    // 0x181531dea: add al, cl
    rax = t284;

    // 0x181531dec: add al, sil
    rax = t284;

    // 0x181531def: sub al, dil
    rax = t284;

    // 0x181531df2: movzx edx, al
    rdx = t286;

    // 0x181531df5: shl edx, 0x1c
    rdx = t287;

    // 0x181531df8: and r15d, 0xfffffff
    r15 = t288;

    // 0x181531e09: mov r10, qword ptr [rbp - 0xf8]
    r10 = v9000;

    // 0x181531e10: mov rdi, r10
    rdi = v10789;

    // 0x181531e13: xor rdi, rsi
    rdi = t289;

    // 0x181531e16: imul rdi, rsi
    rdi = t290;

    // 0x181531e1a: mov rcx, rdi
    rcx = v10800;

    // 0x181531e1d: shr rcx, 0x3c
    rcx = t291;

    // 0x181531e21: mov rax, rdi
    rax = v10800;

    // 0x181531e24: shr rax, 0x20
    rax = t292;

    // 0x181531e28: shr rax, cl
    rax = t293;

    // 0x181531e2b: or r15d, edx
    r15 = t294;

    // 0x181531e35: xor rax, rdi
    rax = t295;

    // 0x181531e38: imul rax, rsi
    rax = t296;

    // 0x181531e46: mov rdi, r10
    rdi = v10789;

    // 0x181531e49: xor rdi, rdx
    rdi = t297;

    // 0x181531e4c: imul rdi, rdx
    rdi = t298;

    // 0x181531e50: mov rcx, rdi
    rcx = v10866;

    // 0x181531e53: shr rcx, 0x3c
    rcx = t299;

    // 0x181531e57: mov rsi, rdi
    rsi = v10866;

    // 0x181531e5a: shr rsi, 0x20
    rsi = t300;

    // 0x181531e5e: shr rsi, cl
    rsi = t301;

    // 0x181531e61: xor rsi, rdi
    rsi = t302;

    // 0x181531e64: imul rsi, rdx
    rsi = t303;

    // 0x181531e68: xor rax, rsi
    rax = t304;

    // 0x181531e75: add rdx, rax
    rdx = t305;

    // 0x181531e82: mov r8, r10
    r8 = v10789;

    // 0x181531e85: xor r8, rdi
    r8 = t306;

    // 0x181531e88: imul r8, rdi
    r8 = t307;

    // 0x181531e8c: mov rcx, r8
    rcx = v10934;

    // 0x181531e8f: shr rcx, 0x3c
    rcx = t308;

    // 0x181531e93: mov rax, r8
    rax = v10934;

    // 0x181531e96: shr rax, 0x20
    rax = t309;

    // 0x181531e9a: shr rax, cl
    rax = t310;

    // 0x181531e9d: xor rax, r8
    rax = t311;

    // 0x181531ea0: imul rax, rdi
    rax = t312;

    // 0x181531ea4: xor rax, rsi
    rax = t313;

    // 0x181531eb1: mov r8, r10
    r8 = v10789;

    // 0x181531eb4: xor r8, rdi
    r8 = t314;

    // 0x181531eb7: imul r8, rdi
    r8 = t315;

    // 0x181531ebb: mov rcx, r8
    rcx = v10992;

    // 0x181531ebe: shr rcx, 0x3c
    rcx = t316;

    // 0x181531ec2: mov r9, r8
    r9 = v10992;

    // 0x181531ec5: shr r9, 0x20
    r9 = t317;

    // 0x181531ec9: shr r9, cl
    r9 = t318;

    // 0x181531ed6: xor rcx, rax
    rcx = t319;

    // 0x181531ed9: xor r9, r8
    r9 = t320;

    // 0x181531edc: imul r9, rdi
    r9 = t321;

    // 0x181531ee0: xor r9, rsi
    r9 = t322;

    // 0x181531eed: xor rdi, r9
    rdi = t323;

    // 0x181531ef2: or rdi, rcx
    rdi = t324;

    // 0x181531ef5: sete al
    rax = t325;

    // 0x181531f02: mov r9, r10
    r9 = v10789;

    // 0x181531f05: xor r9, rdi
    r9 = t326;

    // 0x181531f08: imul r9, rdi
    r9 = t327;

    // 0x181531f0c: mov rcx, r9
    rcx = v11084;

    // 0x181531f0f: shr rcx, 0x3c
    rcx = t328;

    // 0x181531f13: mov r8, r9
    r8 = v11084;

    // 0x181531f16: shr r8, 0x20
    r8 = t329;

    // 0x181531f1a: shr r8, cl
    r8 = t330;

    // 0x181531f1d: xor r8, r9
    r8 = t331;

    // 0x181531f20: imul r8, rdi
    r8 = t332;

    // 0x181531f24: xor r8, rsi
    r8 = t333;

    // 0x181531f39: sete cl
    rcx = t334;

    // 0x181531f3c: and ecx, eax
    rcx = t335;

    // 0x181531f3e: mov r8, rcx
    r8 = v11146;

    // 0x181531f4b: mov r10, qword ptr [rbp - 0x88]
    r10 = v9104;

    // 0x181531f52: mov rdi, r10
    rdi = v11157;

    // 0x181531f55: xor rdi, rsi
    rdi = v11155;

    // 0x181531f5c: mov rcx, rdi
    rcx = v11168;

    // 0x181531f63: mov rax, rdi
    rax = v11168;

    // 0x181531f6d: imul r8, rdx
    r8 = t336;

    // 0x181531f71: mov r9, r8
    r9 = v11197;

    // 0x181531f85: mov rsi, r10
    rsi = v11157;

    // 0x181531f88: xor rsi, rdx
    rsi = v11214;

    // 0x181531f8f: mov rcx, rsi
    rcx = v11225;

    // 0x181531f96: mov rdi, rsi
    rdi = v11225;

    // 0x181531fc1: mov rdi, r10
    rdi = v11157;

    // 0x181531fc4: xor rdi, rsi
    rdi = v11281;

    // 0x181531fcb: mov rcx, rdi
    rcx = v11292;

    // 0x181531fd2: mov r8, rdi
    r8 = v11292;

    // 0x181532016: sub r13, r9
    r13 = t337;

    // 0x181532020: add r13, 0x2ed2e
    r13 = t338;

    // 0x181532042: mov rdi, r10
    rdi = v11157;

    // 0x181532045: xor rdi, rsi
    rdi = v11432;

    // 0x18153204c: mov rcx, rdi
    rcx = v11443;

    // 0x181532053: mov r8, rdi
    r8 = v11443;

    // 0x18153207b: mov rdi, rdx
    rdi = v11514;

    // 0x181532088: mov r8, r10
    r8 = v11157;

    // 0x18153208b: xor r8, rdx
    r8 = v11518;

    // 0x181532092: mov rcx, r8
    rcx = v11529;

    // 0x181532099: mov rsi, r8
    rsi = v11529;

    // 0x1815320b4: add r13, r9
    r13 = v11201;

    // 0x1815320b7: mov rax, rsi
    rax = v11569;

    // 0x1815320ba: sub rax, r13
    rax = t339;

    // 0x1815320c7: add r11, rax
    r11 = t340;

    // 0x1815320d4: mov r10, qword ptr [rbp - 0xb8]
    r10 = v8987;

    // 0x1815320db: mov rsi, r10
    rsi = v11617;

    // 0x1815320de: xor rsi, rax
    rsi = t341;

    // 0x1815320e1: imul rsi, rax
    rsi = t342;

    // 0x1815320e5: mov rcx, rsi
    rcx = v11628;

    // 0x1815320e8: shr rcx, 0x3c
    rcx = t343;

    // 0x1815320ec: mov rdx, rsi
    rdx = v11628;

    // 0x1815320ef: shr rdx, 0x20
    rdx = t344;

    // 0x1815320f3: shr rdx, cl
    rdx = t345;

    // 0x1815320f9: mov r9, rdi
    r9 = v11516;

    // 0x181532106: xor rdx, rsi
    rdx = t346;

    // 0x181532109: imul rdx, rax
    rdx = t347;

    // 0x181532117: mov rdi, r10
    rdi = v11617;

    // 0x18153211a: xor rdi, rsi
    rdi = t348;

    // 0x18153211d: imul rdi, rsi
    rdi = t349;

    // 0x181532121: mov rcx, rdi
    rcx = v11701;

    // 0x181532124: shr rcx, 0x3c
    rcx = t350;

    // 0x181532128: mov rax, rdi
    rax = v11701;

    // 0x18153212b: shr rax, 0x20
    rax = t351;

    // 0x18153212f: shr rax, cl
    rax = t352;

    // 0x181532132: xor rax, rdi
    rax = t353;

    // 0x181532135: imul rax, rsi
    rax = t354;

    // 0x181532139: xor rdx, rax
    rdx = t355;

    // 0x181532146: mov rdi, r10
    rdi = v11617;

    // 0x181532149: xor rdi, rsi
    rdi = t356;

    // 0x18153214c: imul rdi, rsi
    rdi = t357;

    // 0x181532150: mov rcx, rdi
    rcx = v11759;

    // 0x181532153: shr rcx, 0x3c
    rcx = t358;

    // 0x181532157: mov r8, rdi
    r8 = v11759;

    // 0x18153215a: shr r8, 0x20
    r8 = t359;

    // 0x18153215e: shr r8, cl
    r8 = t360;

    // 0x18153216b: xor rcx, rdx
    rcx = t361;

    // 0x18153216e: xor r8, rdi
    r8 = t362;

    // 0x181532171: imul r8, rsi
    r8 = t363;

    // 0x181532175: xor r8, rax
    r8 = t364;

    // 0x181532182: xor rdx, r8
    rdx = t365;

    // 0x181532185: or rdx, rcx
    rdx = t366;

    // 0x181532192: mov rdi, r10
    rdi = v11617;

    // 0x181532195: xor rdi, rsi
    rdi = t367;

    // 0x181532198: imul rdi, rsi
    rdi = t368;

    // 0x18153219c: mov rcx, rdi
    rcx = v11842;

    // 0x18153219f: shr rcx, 0x3c
    rcx = t369;

    // 0x1815321a3: mov r8, rdi
    r8 = v11842;

    // 0x1815321a6: shr r8, 0x20
    r8 = t370;

    // 0x1815321aa: shr r8, cl
    r8 = t371;

    // 0x1815321ad: xor r8, rdi
    r8 = t372;

    // 0x1815321b0: imul r8, rsi
    r8 = t373;

    // 0x1815321b4: xor r8, rax
    r8 = t374;

    // 0x1815321c1: xor rcx, r8
    rcx = t375;

    // 0x1815321db: mov r8, qword ptr [rbp - 0x68]
    r8 = v8810;

    // 0x1815321e2: add r13, r11
    r13 = v11587;

    // 0x1815321ef: sub r11, r13
    r11 = t376;

    // 0x181532202: or rcx, rdx
    rcx = t377;

    // 0x181532205: sete sil
    rsi = t378;

    // 0x181532213: mov r9, r10
    r9 = v11617;

    // 0x181532216: xor r9, rdx
    r9 = t379;

    // 0x181532219: imul r9, rdx
    r9 = t380;

    // 0x18153221d: mov rcx, r9
    rcx = v11999;

    // 0x181532220: shr rcx, 0x3c
    rcx = t381;

    // 0x181532224: mov rdi, r9
    rdi = v11999;

    // 0x181532227: shr rdi, 0x20
    rdi = t382;

    // 0x18153222b: shr rdi, cl
    rdi = t383;

    // 0x18153222e: xor rdi, r9
    rdi = t384;

    // 0x181532231: imul rdi, rdx
    rdi = t385;

    // 0x181532235: xor rdi, rax
    rdi = t386;

    // 0x18153223f: mov rax, rdi
    rax = v12039;

    // 0x181532242: sub rax, r13
    rax = t387;

    // 0x181532245: sub rax, r11
    rax = v12059;

    // 0x181532252: add r9, rax
    r9 = t388;

    // 0x18153226e: add rax, r13
    rax = v11937;

    // 0x18153227b: sub r10, rax
    r10 = t389;

    // 0x181532288: imul rdi, qword ptr [rbp - 0xb0]
    rdi = t390;

    // 0x18153229a: mov rdx, rdi
    rdx = v12140;

    // 0x18153229d: xor rdx, r15
    rdx = t391;

    // 0x1815322a0: imul rdx, r15
    rdx = t392;

    // 0x1815322a4: mov rcx, rdx
    rcx = v12155;

    // 0x1815322a7: shr rcx, 0x3c
    rcx = t393;

    // 0x1815322ab: mov r14, rdx
    r14 = v12155;

    // 0x1815322ae: shr r14, 0x20
    r14 = t394;

    // 0x1815322b2: shr r14, cl
    r14 = t395;

    // 0x1815322bf: mov rax, rdi
    rax = v12140;

    // 0x1815322c2: xor rax, r8
    rax = t396;

    // 0x1815322c5: imul rax, r8
    rax = t397;

    // 0x1815322c9: mov rcx, rax
    rcx = v12195;

    // 0x1815322cc: shr rcx, 0x3c
    rcx = t398;

    // 0x1815322d0: mov rsi, rax
    rsi = v12195;

    // 0x1815322d3: shr rsi, 0x20
    rsi = t399;

    // 0x1815322d7: shr rsi, cl
    rsi = t400;

    // 0x1815322da: xor r14, rdx
    r14 = t401;

    // 0x1815322dd: imul r14, r15
    r14 = t402;

    // 0x1815322e1: xor rsi, rax
    rsi = t403;

    // 0x1815322e4: imul rsi, r8
    rsi = t404;

    // 0x1815322e8: mov r12, qword ptr [rbp - 8]
    r12 = v9213;

    // 0x181532303: xor r14, rsi
    r14 = t405;

    // 0x181532313: sete r14b
    r14 = t406;

    // 0x181532325: mov rdx, rdi
    rdx = v12140;

    // 0x181532328: xor rdx, rax
    rdx = t407;

    // 0x18153232b: imul rdx, rax
    rdx = t408;

    // 0x18153232f: mov rcx, rdx
    rcx = v12308;

    // 0x181532332: shr rcx, 0x3c
    rcx = t409;

    // 0x181532336: mov r8, rdx
    r8 = v12308;

    // 0x181532339: shr r8, 0x20
    r8 = t410;

    // 0x18153233d: shr r8, cl
    r8 = t411;

    // 0x181532340: xor r8, rdx
    r8 = t412;

    // 0x181532343: imul r8, rax
    r8 = t413;

    // 0x181532347: xor r8, rsi
    r8 = t414;

    // 0x181532357: sete r15b
    r15 = t415;

    // 0x181532369: mov rdx, rdi
    rdx = v12140;

    // 0x18153236c: xor rdx, rax
    rdx = t416;

    // 0x18153236f: imul rdx, rax
    rdx = t417;

    // 0x181532373: mov rcx, rdx
    rcx = v12382;

    // 0x181532376: shr rcx, 0x3c
    rcx = t418;

    // 0x18153237a: mov r8, rdx
    r8 = v12382;

    // 0x18153237d: shr r8, 0x20
    r8 = t419;

    // 0x181532381: shr r8, cl
    r8 = t420;

    // 0x181532384: xor r8, rdx
    r8 = t421;

    // 0x181532387: imul r8, rax
    r8 = t422;

    // 0x18153238b: xor r8, rsi
    r8 = t423;

    // 0x18153239b: sete bl
    rbx = t424;

    // 0x1815323ae: mov rdx, rdi
    rdx = v12140;

    // 0x1815323b1: xor rdx, rax
    rdx = t425;

    // 0x1815323b4: imul rdx, rax
    rdx = t426;

    // 0x1815323b8: mov rcx, rdx
    rcx = v12456;

    // 0x1815323bb: shr rcx, 0x3c
    rcx = t427;

    // 0x1815323bf: mov r8, rdx
    r8 = v12456;

    // 0x1815323c2: shr r8, 0x20
    r8 = t428;

    // 0x1815323c6: shr r8, cl
    r8 = t429;

    // 0x1815323c9: xor r8, rdx
    r8 = t430;

    // 0x1815323cc: imul r8, rax
    r8 = t431;

    // 0x1815323d0: xor r8, rsi
    r8 = t432;

    // 0x1815323d3: sub r8, r13
    r8 = t433;

    // 0x1815323d6: sub r8, r11
    r8 = v12503;

    // 0x1815323d9: sub r8, r9
    r8 = v12511;

    // 0x1815323dc: sub r8, r10
    r8 = v12519;

    // 0x1815323e9: add rax, r8
    rax = t434;

    // 0x1815323ec: mov rcx, qword ptr [rbp - 0x198]
    rcx = v8735;

    // 0x1815323f3: mov rdx, qword ptr [rbp - 0x188]
    rdx = v11201;

    // 0x1815323fa: add rcx, rdx
    rcx = t435;

    // 0x181532404: mov r13, qword ptr [rbp - 0xf0]
    r13 = v11408;

    // 0x18153240b: add r13, rcx
    r13 = v12549;

    // 0x18153240e: add r13, qword ptr [rbp - 0x88]
    r13 = v12570;

    // 0x181532415: add r13, qword ptr [rbp - 0x90]
    r13 = v12578;

    // 0x18153241c: add r13, r10
    r13 = v12586;

    // 0x18153241f: mov ecx, r15d
    rcx = t436;

    // 0x181532422: and cl, r14b
    rcx = t437;

    // 0x181532425: and cl, bl
    rcx = t438;

    // 0x181532427: movzx ecx, cl
    rcx = t439;

    // 0x181532431: mov r9, rcx
    r9 = v12623;

    // 0x181532445: add r13, rcx
    r13 = t440;

    // 0x181532448: add r13, rax
    r13 = v12649;

    // 0x18153245c: mov rdx, rdi
    rdx = v12140;

    // 0x18153245f: xor rdx, rax
    rdx = t441;

    // 0x181532462: imul rdx, rax
    rdx = t442;

    // 0x181532466: mov rcx, rdx
    rcx = v12687;

    // 0x181532469: shr rcx, 0x3c
    rcx = t443;

    // 0x18153246d: mov rsi, rdx
    rsi = v12687;

    // 0x181532470: shr rsi, 0x20
    rsi = t444;

    // 0x181532474: shr rsi, cl
    rsi = t445;

    // 0x181532477: xor rsi, rdx
    rsi = t446;

    // 0x18153247a: imul rsi, rax
    rsi = t447;

    // 0x18153248f: xor rdi, rax
    rdi = t448;

    // 0x181532492: imul rdi, rax
    rdi = t449;

    // 0x181532496: mov rcx, rdi
    rcx = v12747;

    // 0x181532499: shr rcx, 0x3c
    rcx = t450;

    // 0x18153249d: mov rdx, rdi
    rdx = v12747;

    // 0x1815324a0: shr rdx, 0x20
    rdx = t451;

    // 0x1815324a4: shr rdx, cl
    rdx = t452;

    // 0x1815324a7: xor rdx, rdi
    rdx = t453;

    // 0x1815324aa: imul rdx, rax
    rdx = t454;

    // 0x1815324b5: xor rdx, rsi
    rdx = t455;

    // 0x1815324c9: xor rcx, rdx
    rcx = t456;

    // 0x1815324d6: add rax, rcx
    rax = t457;

    // 0x1815324d9: mov edx, eax
    rdx = t458;

    // 0x1815324e0: and edx, ecx
    rdx = t459;

    // 0x1815324e2: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8748;

    // 0x1815324e6: lea r13d, [rax + rsi]
    r13 = t460;

    // 0x1815324ea: and r13d, ecx
    r13 = t461;

    // 0x1815324ed: mov rsi, rax
    rsi = v12827;

    // 0x1815324f0: shr rsi, 0x17
    rsi = t462;

    // 0x1815324f4: mov edi, esi
    rdi = t463;

    // 0x1815324f6: and edi, ecx
    rdi = t464;

    // 0x181532502: seta cl
    rcx = t465;

    // 0x181532505: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9271;

    // 0x18153250c: add edx, ecx
    rdx = t466;

    // 0x18153250e: add esi, edx
    rsi = t467;

    // 0x181532510: mov r8, rdx
    r8 = v12903;

    // 0x181532513: mov edx, esi
    rdx = t467;

    // 0x181532515: shl rsi, 0x17
    rsi = t468;

    // 0x181532519: or r13, rsi
    r13 = t469;

    // 0x18153251c: shr rax, 0x2e
    rax = t470;

    // 0x181532520: add eax, dword ptr [rbp - 0xa0]
    rax = t471;

    // 0x181532526: and edx, ebx
    rdx = t472;

    // 0x18153252c: seta sil
    rsi = t473;

    // 0x181532539: sete dl
    rdx = t474;

    // 0x18153253c: and edx, ecx
    rdx = t475;

    // 0x18153253e: or edx, esi
    rdx = t476;

    // 0x181532540: add edx, eax
    rdx = t477;

    // 0x181532542: shl rdx, 0x2e
    rdx = t478;

    // 0x181532550: and r13, rax
    r13 = t479;

    // 0x181532553: or r13, rdx
    r13 = t480;

    // 0x181532556: mov rax, r13
    rax = v13036;

    // 0x181532559: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8823;

    // 0x181532560: sub rax, rcx
    rax = t481;

    // 0x181532567: add rax, rcx
    rax = v13045;

    // 0x181532571: mov r15, qword ptr [rbp - 0x58]
    r15 = v9737;

    // 0x18153257e: mov r14, qword ptr [rbp - 0x168]
    r14 = v9230;

    // 0x1815325b0: seta dil
    rdi = t482;

    // 0x1815325ea: mov r8d, edi
    r8 = t483;

    // 0x1815325ed: sub r8b, dl
    r8 = t484;

    // 0x1815325f4: sete r8b
    r8 = t485;

    // 0x1815325f8: and r8b, dil
    r8 = t484;

    // 0x1815325fb: or r8b, sil
    r8 = t484;

    // 0x18153260e: add r8b, r9b
    r8 = t484;

    // 0x181532611: sub r8b, bl
    r8 = t484;

    // 0x181532618: mov eax, r8d
    rax = t486;

    // 0x18153261b: shl al, 6
    rax = t487;

    // 0x181532630: mov rdi, rax
    rdi = v13370;

    // 0x181532633: xor rdi, rsi
    rdi = v13372;

    // 0x18153263a: mov rcx, rdi
    rcx = v13383;

    // 0x181532641: mov rdx, rdi
    rdx = v13383;

    // 0x18153265c: mov rdi, rax
    rdi = v13370;

    // 0x18153265f: xor rdi, rsi
    rdi = v13423;

    // 0x181532666: mov rcx, rdi
    rcx = v13434;

    // 0x18153266d: mov r8, rdi
    r8 = v13434;

    // 0x181532698: mov r8, rax
    r8 = v13370;

    // 0x18153269b: xor r8, rdi
    r8 = v13490;

    // 0x1815326a2: mov rcx, r8
    rcx = v13501;

    // 0x1815326a9: mov r9, r8
    r9 = v13501;

    // 0x1815326d4: xor rax, r9
    rax = v13557;

    // 0x1815326db: mov rcx, rax
    rcx = v13566;

    // 0x1815326e2: mov r8, rax
    r8 = v13566;

    // 0x1815326ec: or rdi, rsi
    rdi = v13483;

    // 0x181532706: or rax, rdi
    rax = v13595;

    // 0x1815327d1: mov r8, rdx
    r8 = v13951;

    // 0x1815327d4: xor r8, rsi
    r8 = v13953;

    // 0x1815327db: mov rcx, r8
    rcx = v13964;

    // 0x1815327e2: mov rdi, r8
    rdi = v13964;

    // 0x1815327fd: mov r9, rdx
    r9 = v13951;

    // 0x181532800: xor r9, r8
    r9 = v14004;

    // 0x181532807: mov rcx, r9
    rcx = v14015;

    // 0x18153280e: mov rsi, r9
    rsi = v14015;

    // 0x18153282c: mov rbx, rdx
    rbx = v13951;

    // 0x18153282f: xor rbx, r11
    rbx = v14062;

    // 0x181532836: mov rcx, rbx
    rcx = v14073;

    // 0x18153283d: mov r9, rbx
    r9 = v14073;

    // 0x181532868: xor rdx, rdi
    rdx = v14129;

    // 0x18153286f: mov rcx, rdx
    rcx = v14138;

    // 0x181532876: mov r11, rdx
    r11 = v14138;

    // 0x1815328a4: or rdx, r8
    rdx = v14104;

    // 0x1815328a7: or rdx, rcx
    rdx = v14169;

    // 0x181532961: mov rdi, rax
    rdi = v14523;

    // 0x181532964: mov r11, rax
    r11 = v14523;

    // 0x181532967: xor rdi, rdx
    rdi = v14525;

    // 0x18153296e: mov rcx, rdi
    rcx = v14538;

    // 0x181532975: mov rsi, rdi
    rsi = v14538;

    // 0x181532989: mov r9, rax
    r9 = v14523;

    // 0x18153298c: xor r9, r8
    r9 = v14567;

    // 0x181532993: mov rcx, r9
    rcx = v14578;

    // 0x18153299a: mov rax, r9
    rax = v14578;

    // 0x1815329d3: mov rdi, r11
    rdi = v14529;

    // 0x1815329d6: xor rdi, rsi
    rdi = v14645;

    // 0x1815329dd: mov rcx, rdi
    rcx = v14667;

    // 0x1815329e4: mov r8, rdi
    r8 = v14667;

    // 0x181532a0f: mov r8, r11
    r8 = v14529;

    // 0x181532a12: xor r8, rdi
    r8 = v14723;

    // 0x181532a19: mov rcx, r8
    rcx = v14734;

    // 0x181532a20: mov r9, r8
    r9 = v14734;

    // 0x181532a2a: or rsi, rdx
    rsi = v14638;

    // 0x181532a44: or rax, rsi
    rax = v14763;

    // 0x181532b02: mov rax, rcx
    rax = v15120;

    // 0x181532b05: mov r9, rcx
    r9 = v15120;

    // 0x181532b08: xor rax, rsi
    rax = v15122;

    // 0x181532b0f: mov rcx, rax
    rcx = v15135;

    // 0x181532b16: mov rdx, rax
    rdx = v15135;

    // 0x181532b2d: mov r8, r9
    r8 = v15126;

    // 0x181532b30: xor r8, rdi
    r8 = v15171;

    // 0x181532b37: mov rcx, r8
    rcx = v15182;

    // 0x181532b3e: mov rax, r8
    rax = v15182;

    // 0x181532b60: mov rdi, r9
    rdi = v15126;

    // 0x181532b6a: xor rdi, rsi
    rdi = v15233;

    // 0x181532b71: mov rcx, rdi
    rcx = v15255;

    // 0x181532b78: mov r8, rdi
    r8 = v15255;

    // 0x181532ba6: or rdx, rcx
    rdx = v15286;

    // 0x181532bb3: mov rdi, r9
    rdi = v15126;

    // 0x181532bb6: xor rdi, rsi
    rdi = v15327;

    // 0x181532bbd: mov rcx, rdi
    rcx = v15338;

    // 0x181532bc4: mov r8, rdi
    r8 = v15338;

    // 0x181532be5: or rax, rdx
    rax = v15320;

    // 0x181532c18: mov r9, qword ptr [rbp - 0x110]
    r9 = v8750;

    // 0x181532c4b: mov rax, r8
    rax = v15503;

    // 0x181532c51: mov rcx, rax
    rcx = v15514;

    // 0x181532c7f: mov rdx, r9
    rdx = v15455;

    // 0x181532c82: mov r9, qword ptr [rbp - 0x68]
    r9 = v8810;

    // 0x181532c89: or r9, rax
    r9 = v15569;

    // 0x181532c8c: mov r10, qword ptr [rbp - 8]
    r10 = v9213;

    // 0x181532c93: or rdx, r9
    rdx = v15587;

    // 0x181532c96: mov al, byte ptr [rbp - 0x38]
    rax = t488;

    // 0x181532c99: and al, byte ptr [rbp - 0x98]
    rax = t489;

    // 0x181532c9f: and al, byte ptr [rbp - 0x40]
    rax = t490;

    // 0x181532ca2: movzx eax, al
    rax = t491;

    // 0x181532ca8: or rdx, qword ptr [rbp - 0xf8]
    rdx = v15603;

    // 0x181532caf: or rdx, qword ptr [rbp - 0xc0]
    rdx = v15637;

    // 0x181532cb6: or rdx, rax
    rdx = v15644;

    // 0x181532cb9: mov r10, rdx
    r10 = v15651;

    // 0x181532cd8: mov rax, r8
    rax = v15503;

    // 0x181532ce4: add rax, qword ptr [rbp - 0x28]
    rax = v15674;

    // 0x181532ce8: adc rsi, qword ptr [rbp - 0x20]
    rsi = v15687;

    // 0x181532cf3: imul rsi, r10
    rsi = v15703;

    // 0x181532cf7: mul r10
    rax = v15695;

    // 0x181532cfa: add rdx, rsi
    rdx = v15722;

    // 0x181532d11: mov rax, qword ptr [rbp - 0xe8]
    rax = v9930;

    // 0x181532d18: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8935;

    // 0x181532d1c: sub rax, rcx
    rax = t492;

    // 0x181532d1f: mov r15, qword ptr [rbp - 0x88]
    r15 = v12623;

    // 0x181532d2a: add rax, rcx
    rax = v15779;

    // 0x181532d3e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v12257;

    // 0x181532d49: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8961;

    // 0x181532d50: add rax, rsi
    rax = v15822;

    // 0x181532d61: sub rdx, rsi
    rdx = t493;

    // 0x181532d64: add rdx, r13
    rdx = t494;

    // 0x181532d6b: add rdx, rax
    rdx = v15824;

    // 0x181532d7f: xor rax, qword ptr [rbp - 0x178]
    rax = t495;

    // 0x181532d90: add rcx, rax
    rcx = t496;

    // 0x181532d93: mov eax, ecx
    rax = t497;

    // 0x181532d95: mov r13, qword ptr [rbp - 0x78]
    r13 = v9013;

    // 0x181532d99: and eax, r13d
    rax = t498;

    // 0x181532d9c: add eax, eax
    rax = t499;

    // 0x181532d9e: lea r12d, [rcx + r13]
    r12 = t500;

    // 0x181532da2: mov esi, r12d
    rsi = t500;

    // 0x181532da5: sub r12d, eax
    r12 = t501;

    // 0x181532da8: mov rax, r13
    rax = v15899;

    // 0x181532daf: mov rdx, rcx
    rdx = v15888;

    // 0x181532db2: shr rdx, 0x16
    rdx = t502;

    // 0x181532db6: and eax, edx
    rax = t503;

    // 0x181532dc2: and esi, edi
    rsi = t504;

    // 0x181532dc4: and r12d, edi
    r12 = t505;

    // 0x181532dc7: mov r10, r13
    r10 = v15899;

    // 0x181532dce: mov r8, rcx
    r8 = v15888;

    // 0x181532dd1: shr r8, 0x17
    r8 = t506;

    // 0x181532dd5: lea r9d, [r8 + r10]
    r9 = t507;

    // 0x181532de0: seta dil
    rdi = t508;

    // 0x181532de9: seta dl
    rdx = t509;

    // 0x181532dec: add r9d, edi
    r9 = t510;

    // 0x181532def: mov ebx, r9d
    rbx = t510;

    // 0x181532df2: sub r9d, eax
    r9 = t511;

    // 0x181532df5: sub r9d, edx
    r9 = t512;

    // 0x181532df8: mov r11d, r9d
    r11 = t512;

    // 0x181532dfb: shl r9, 0x17
    r9 = t513;

    // 0x181532dff: or r12, r9
    r12 = t514;

    // 0x181532e02: mov r9, r13
    r9 = v15899;

    // 0x181532e09: mov rsi, rcx
    rsi = v15888;

    // 0x181532e0c: shr rcx, 0x2d
    rcx = t515;

    // 0x181532e10: and r13d, ecx
    r13 = t516;

    // 0x181532e18: and ebx, ecx
    rbx = t517;

    // 0x181532e1a: and r11d, ecx
    r11 = t518;

    // 0x181532e21: shr rsi, 0x2e
    rsi = t519;

    // 0x181532e2b: seta r14b
    r14 = t520;

    // 0x181532e2f: add r8d, edi
    r8 = t521;

    // 0x181532e3b: sete cl
    rcx = t522;

    // 0x181532e3e: and ecx, edi
    rcx = t523;

    // 0x181532e40: or ecx, r14d
    rcx = t524;

    // 0x181532e48: seta dil
    rdi = t525;

    // 0x181532e4c: add eax, edx
    rax = t526;

    // 0x181532e4e: neg eax
    rax = t527;

    // 0x181532e57: sete bl
    rbx = t528;

    // 0x181532e5a: and ebx, edx
    rbx = t529;

    // 0x181532e5c: or ebx, edi
    rbx = t530;

    // 0x181532e5e: add ebx, r13d
    rbx = t531;

    // 0x181532e61: add esi, r9d
    rsi = t532;

    // 0x181532e64: add esi, ecx
    rsi = t533;

    // 0x181532e66: sub esi, ebx
    rsi = t534;

    // 0x181532e72: and r12, rax
    r12 = t535;

    // 0x181532e75: shl rsi, 0x2e
    rsi = t536;

    // 0x181532e79: mov rax, qword ptr [rbp - 0x80]
    rax = v8974;

    // 0x181532e7d: sub r12, rax
    r12 = t537;

    // 0x181532e80: add r12, rsi
    r12 = t538;

    // 0x181532e87: add r12, rax
    r12 = v16327;

    // 0x181532e91: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x181532e96: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x181532ea0: mov rsi, rax
    rsi = v16372;

    // 0x181532ea3: mov r10, rax
    r10 = v16372;

    // 0x181532eaf: mov rdi, r15
    rdi = v16385;

    // 0x181532ec4: mov rcx, r15
    rcx = v16385;

    // 0x181532ef8: mov rsi, r10
    rsi = v16376;

    // 0x181532eff: mov r9, r15
    r9 = v16385;

    // 0x181532f44: mov rdi, rax
    rdi = v16646;

    // 0x181532f47: xor rdi, rsi
    rdi = v16648;

    // 0x181532f4e: mov rcx, rdi
    rcx = v16659;

    // 0x181532f55: mov rdx, rdi
    rdx = v16659;

    // 0x181532f70: mov rdi, rax
    rdi = v16646;

    // 0x181532f73: xor rdi, rsi
    rdi = v16699;

    // 0x181532f7a: mov rcx, rdi
    rcx = v16710;

    // 0x181532f81: mov r8, rdi
    r8 = v16710;

    // 0x181532fac: mov r8, rax
    r8 = v16646;

    // 0x181532faf: xor r8, rdi
    r8 = v16766;

    // 0x181532fb6: mov rcx, r8
    rcx = v16777;

    // 0x181532fbd: mov r9, r8
    r9 = v16777;

    // 0x181532fe8: xor rax, r8
    rax = v16833;

    // 0x181532fef: mov rcx, rax
    rcx = v16842;

    // 0x181532ff6: mov r9, rax
    r9 = v16842;

    // 0x181533000: or rdi, rsi
    rdi = v16759;

    // 0x18153301c: or rax, rdi
    rax = v16871;

    // 0x181533029: mov rsi, r15
    rsi = v16385;

    // 0x181533030: mov rax, r10
    rax = v16376;

    // 0x18153303e: mov rdx, r15
    rdx = v16385;

    // 0x181533045: mov rcx, r10
    rcx = v16376;

    // 0x181533072: mov rsi, r15
    rsi = v16385;

    // 0x181533079: mov r9, r10
    r9 = v16376;

    // 0x1815330c6: mov rdi, rax
    rdi = v17210;

    // 0x1815330c9: xor rdi, rsi
    rdi = v17212;

    // 0x1815330d0: mov rcx, rdi
    rcx = v17223;

    // 0x1815330d7: mov rdx, rdi
    rdx = v17223;

    // 0x1815330f2: mov rdi, rax
    rdi = v17210;

    // 0x1815330f5: xor rdi, rsi
    rdi = v17263;

    // 0x1815330fc: mov rcx, rdi
    rcx = v17274;

    // 0x181533103: mov r8, rdi
    r8 = v17274;

    // 0x18153312e: mov r8, rax
    r8 = v17210;

    // 0x181533131: xor r8, rdi
    r8 = v17330;

    // 0x181533138: mov rcx, r8
    rcx = v17341;

    // 0x18153313f: mov r9, r8
    r9 = v17341;

    // 0x18153316a: xor rax, r8
    rax = v17397;

    // 0x181533171: mov rcx, rax
    rcx = v17406;

    // 0x181533178: mov r9, rax
    r9 = v17406;

    // 0x181533182: or rdi, rsi
    rdi = v17323;

    // 0x18153319e: or rax, rdi
    rax = v17435;

    // 0x1815331cf: mov r11, rdx
    r11 = v17534;

    // 0x1815331e3: mov rcx, r15
    rcx = v16385;

    // 0x1815331ee: mov r8, r13
    r8 = v17512;

    // 0x1815331f5: mov r12, r10
    r12 = v16376;

    // 0x181533200: mov rcx, r11
    rcx = v17538;

    // 0x181533241: mov r9, r13
    r9 = v17512;

    // 0x181533251: mov r10, r11
    r10 = v17538;

    // 0x1815332a3: mov rdx, rsi
    rdx = v17902;

    // 0x1815332a6: xor rdx, rax
    rdx = v17904;

    // 0x1815332ad: mov rcx, rdx
    rcx = v17915;

    // 0x1815332b4: mov r8, rdx
    r8 = v17915;

    // 0x1815332cf: mov r9, rsi
    r9 = v17902;

    // 0x1815332d2: xor r9, rax
    r9 = v17955;

    // 0x1815332d9: mov rcx, r9
    rcx = v17966;

    // 0x1815332e0: mov rdx, r9
    rdx = v17966;

    // 0x1815332fe: mov r10, rsi
    r10 = v17902;

    // 0x181533301: xor r10, r9
    r10 = v18013;

    // 0x181533308: mov rcx, r10
    rcx = v18024;

    // 0x18153330f: mov rax, r10
    rax = v18024;

    // 0x18153333a: xor rsi, rdx
    rsi = v18080;

    // 0x181533341: mov rcx, rsi
    rcx = v18089;

    // 0x181533348: mov r9, rsi
    r9 = v18089;

    // 0x18153335f: or rcx, rbx
    rcx = v18055;

    // 0x18153337b: or rax, rcx
    rax = v18127;

    // 0x181533393: mov r8, qword ptr [rbp - 8]
    r8 = v16376;

    // 0x1815333a0: mov r9, r11
    r9 = v17538;

    // 0x18153346e: mov rbx, rsi
    rbx = v18592;

    // 0x181533471: xor rbx, rdx
    rbx = v18594;

    // 0x181533478: mov rcx, rbx
    rcx = v18605;

    // 0x18153347f: mov rax, rbx
    rax = v18605;

    // 0x181533493: mov r8, rsi
    r8 = v18592;

    // 0x181533496: xor r8, rdi
    r8 = v18634;

    // 0x18153349d: mov rcx, r8
    rcx = v18645;

    // 0x1815334a4: mov r10, r8
    r10 = v18645;

    // 0x1815334d6: mov rdi, rsi
    rdi = v18592;

    // 0x1815334d9: xor rdi, rax
    rdi = v18712;

    // 0x1815334e0: mov rcx, rdi
    rcx = v18723;

    // 0x1815334e7: mov r8, rdi
    r8 = v18723;

    // 0x181533508: or rax, rdx
    rax = v18705;

    // 0x181533515: xor rsi, rdx
    rsi = v18786;

    // 0x18153351c: mov rcx, rsi
    rcx = v18795;

    // 0x181533523: mov rdi, rsi
    rdi = v18795;

    // 0x181533546: or rcx, rax
    rcx = v18779;

    // 0x18153356f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v17581;

    // 0x1815335d3: mov rdi, rax
    rdi = v19104;

    // 0x1815335d6: xor rdi, rdx
    rdi = v19106;

    // 0x1815335dd: mov rcx, rdi
    rcx = v19117;

    // 0x1815335e4: mov rsi, rdi
    rsi = v19117;

    // 0x1815335fb: mov r8, rax
    r8 = v19104;

    // 0x1815335fe: xor r8, rdi
    r8 = v19153;

    // 0x181533605: mov rcx, r8
    rcx = v19164;

    // 0x18153360c: mov r10, r8
    r10 = v19164;

    // 0x181533641: mov rdi, rax
    rdi = v19104;

    // 0x181533644: xor rdi, rdx
    rdi = v19231;

    // 0x18153364b: mov rcx, rdi
    rcx = v19242;

    // 0x181533652: mov r8, rdi
    r8 = v19242;

    // 0x181533685: xor rax, rdx
    rax = v19305;

    // 0x18153368c: mov rcx, rax
    rcx = v19314;

    // 0x181533693: mov rdi, rax
    rdi = v19314;

    // 0x1815336cf: mov r14, r13
    r14 = v17512;

    // 0x1815336d8: mov r12, qword ptr [rbp - 0x20]
    r12 = v16385;

    // 0x1815336eb: mov rcx, qword ptr [rbp - 8]
    rcx = v16376;

    // 0x1815336f8: mov r15, r9
    r15 = v18227;

    // 0x18153377c: mov rsi, rax
    rsi = v19706;

    // 0x18153377f: mov r11, rax
    r11 = v19706;

    // 0x181533782: xor rsi, rdx
    rsi = v19708;

    // 0x181533789: mov rcx, rsi
    rcx = v19721;

    // 0x181533790: mov rax, rsi
    rax = v19721;

    // 0x1815337a4: mov r8, r11
    r8 = v19712;

    // 0x1815337a7: xor r8, rdi
    r8 = v19750;

    // 0x1815337ae: mov rcx, r8
    rcx = v19761;

    // 0x1815337b5: mov r10, r8
    r10 = v19761;

    // 0x1815337ee: mov rdi, r11
    rdi = v19712;

    // 0x1815337f1: xor rdi, rsi
    rdi = v19828;

    // 0x1815337f8: mov rcx, rdi
    rcx = v19850;

    // 0x1815337ff: mov r8, rdi
    r8 = v19850;

    // 0x18153382a: mov r8, r11
    r8 = v19712;

    // 0x18153382d: xor r8, rdi
    r8 = v19906;

    // 0x181533834: mov rcx, r8
    rcx = v19917;

    // 0x18153383b: mov r10, r8
    r10 = v19917;

    // 0x181533845: or rsi, rdx
    rsi = v19821;

    // 0x18153385f: or rax, rsi
    rax = v19946;

    // 0x181533869: mov r10, r9
    r10 = v18227;

    // 0x181533870: mov rax, r13
    rax = v17512;

    // 0x18153387e: mov rdx, r9
    rdx = v18227;

    // 0x181533885: mov rcx, r13
    rcx = v17512;

    // 0x1815338b9: mov r10, r9
    r10 = v18227;

    // 0x1815338c0: mov r11, r13
    r11 = v17512;

    // 0x18153390b: mov rsi, rax
    rsi = v20278;

    // 0x18153390e: xor rsi, rdi
    rsi = v20280;

    // 0x181533915: mov rcx, rsi
    rcx = v20291;

    // 0x18153391c: mov rdx, rsi
    rdx = v20291;

    // 0x181533933: mov r10, rax
    r10 = v20278;

    // 0x181533936: xor r10, r8
    r10 = v20327;

    // 0x18153393d: mov rcx, r10
    rcx = v20338;

    // 0x181533944: mov rsi, r10
    rsi = v20338;

    // 0x18153394b: shr rsi, cl
    rsi = v20353;

    // 0x181533966: mov r8, rax
    r8 = v20278;

    // 0x181533969: xor r8, rdi
    r8 = v20389;

    // 0x181533970: mov rcx, r8
    rcx = v20400;

    // 0x181533977: mov r10, r8
    r10 = v20400;

    // 0x1815339a5: or rdx, rcx
    rdx = v20431;

    // 0x1815339b2: xor rax, rdi
    rax = v20472;

    // 0x1815339b9: mov rcx, rax
    rcx = v20481;

    // 0x1815339c0: mov r8, rax
    r8 = v20481;

    // 0x1815339e3: or rax, rdx
    rax = v20465;

    // 0x181533a74: mov rdi, rax
    rdi = v20802;

    // 0x181533a77: xor rdi, rdx
    rdi = v20804;

    // 0x181533a7e: mov rcx, rdi
    rcx = v20815;

    // 0x181533a85: mov rsi, rdi
    rsi = v20815;

    // 0x181533a9c: mov r8, rax
    r8 = v20802;

    // 0x181533a9f: xor r8, rdi
    r8 = v20851;

    // 0x181533aa6: mov rcx, r8
    rcx = v20862;

    // 0x181533aad: mov r9, r8
    r9 = v20862;

    // 0x181533ae2: mov rdi, rax
    rdi = v20802;

    // 0x181533ae5: xor rdi, rdx
    rdi = v20929;

    // 0x181533aec: mov rcx, rdi
    rcx = v20940;

    // 0x181533af3: mov r8, rdi
    r8 = v20940;

    // 0x181533b26: xor rax, rdx
    rax = v21003;

    // 0x181533b2d: mov rcx, rax
    rcx = v21012;

    // 0x181533b34: mov rdi, rax
    rdi = v21012;

    // 0x181533b6b: mov rdi, r12
    rdi = v19433;

    // 0x181533b72: mov rbx, qword ptr [rbp - 8]
    rbx = v16376;

    // 0x181533b76: mov rax, rbx
    rax = v21111;

    // 0x181533b84: mov rdx, r12
    rdx = v19433;

    // 0x181533b8b: mov rcx, rbx
    rcx = v21111;

    // 0x181533bba: mov rdi, r12
    rdi = v19433;

    // 0x181533bc1: mov r10, rbx
    r10 = v21111;

    // 0x181533c0f: mov rsi, rax
    rsi = v21382;

    // 0x181533c12: xor rsi, rdx
    rsi = v21384;

    // 0x181533c19: mov rcx, rsi
    rcx = v21395;

    // 0x181533c20: mov rdi, rsi
    rdi = v21395;

    // 0x181533c3b: mov r8, rax
    r8 = v21382;

    // 0x181533c3e: xor r8, rdx
    r8 = v21435;

    // 0x181533c45: mov rcx, r8
    rcx = v21446;

    // 0x181533c4c: mov rsi, r8
    rsi = v21446;

    // 0x181533c77: mov r8, rax
    r8 = v21382;

    // 0x181533c7a: xor r8, rdi
    r8 = v21502;

    // 0x181533c81: mov rcx, r8
    rcx = v21513;

    // 0x181533c88: mov r9, r8
    r9 = v21513;

    // 0x181533cb3: xor rax, r8
    rax = v21569;

    // 0x181533cba: mov rcx, rax
    rcx = v21578;

    // 0x181533cc1: mov r9, rax
    r9 = v21578;

    // 0x181533ccb: or rdi, rdx
    rdi = v21495;

    // 0x181533ce8: or rax, rdi
    rax = v21607;

    // 0x181533cf3: mov r8, r15
    r8 = v19478;

    // 0x181533cfa: mov r12, r14
    r12 = v19421;

    // 0x181533cfd: mov rax, r14
    rax = v19421;

    // 0x181533d0b: mov rsi, r15
    rsi = v19478;

    // 0x181533d12: mov rcx, r14
    rcx = v19421;

    // 0x181533d44: mov rdi, r15
    rdi = v19478;

    // 0x181533d4b: mov r8, r14
    r8 = v19421;

    // 0x181533d98: mov r8, rax
    r8 = v21948;

    // 0x181533d9b: xor r8, rdi
    r8 = v21950;

    // 0x181533da2: mov rcx, r8
    rcx = v21961;

    // 0x181533da9: mov rdx, r8
    rdx = v21961;

    // 0x181533dbd: mov r10, rax
    r10 = v21948;

    // 0x181533dc0: xor r10, r9
    r10 = v21990;

    // 0x181533dc7: mov rcx, r10
    rcx = v22001;

    // 0x181533dce: mov rsi, r10
    rsi = v22001;

    // 0x181533e00: mov r8, rax
    r8 = v21948;

    // 0x181533e03: xor r8, rdx
    r8 = v22068;

    // 0x181533e0a: mov rcx, r8
    rcx = v22079;

    // 0x181533e11: mov r9, r8
    r9 = v22079;

    // 0x181533e32: or rdx, rdi
    rdx = v22061;

    // 0x181533e3f: xor rax, rdi
    rax = v22142;

    // 0x181533e46: mov rcx, rax
    rcx = v22151;

    // 0x181533e4d: mov r8, rax
    r8 = v22151;

    // 0x181533e70: or rax, rdx
    rax = v22135;

    // 0x181533e7a: mov rax, qword ptr [rbp - 0x60]
    rax = v19987;

    // 0x181533e89: mov rcx, qword ptr [rbp - 0x78]
    rcx = v20551;

    // 0x181533e99: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v16919;

    // 0x181533ea0: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v17483;

    // 0x181533eb0: mov rcx, qword ptr [rbp - 0x108]
    rcx = v19386;

    // 0x181533ec5: mov rcx, r14
    rcx = v19421;

    // 0x181533ecc: mov r13, qword ptr [rbp - 0x20]
    r13 = v16385;

    // 0x181533ed8: mov rdx, r15
    rdx = v19478;

    // 0x181533ee6: mov r8, r14
    r8 = v19421;

    // 0x181533ef3: mov rdi, r15
    rdi = v19478;

    // 0x181533ef6: mov r11, r15
    r11 = v19478;

    // 0x181533f3a: mov r8, r14
    r8 = v19421;

    // 0x181533f88: mov r8, rax
    r8 = v22668;

    // 0x181533f8b: xor r8, rdi
    r8 = v22670;

    // 0x181533f92: mov rcx, r8
    rcx = v22681;

    // 0x181533f99: mov rdx, r8
    rdx = v22681;

    // 0x181533fad: mov r10, rax
    r10 = v22668;

    // 0x181533fb0: xor r10, r9
    r10 = v22710;

    // 0x181533fb7: mov rcx, r10
    rcx = v22721;

    // 0x181533fbe: mov rsi, r10
    rsi = v22721;

    // 0x181533ff0: mov r8, rax
    r8 = v22668;

    // 0x181533ff3: xor r8, rdx
    r8 = v22788;

    // 0x181533ffa: mov rcx, r8
    rcx = v22799;

    // 0x181534001: mov r9, r8
    r9 = v22799;

    // 0x181534022: or rdx, rdi
    rdx = v22781;

    // 0x18153402f: xor rax, rdi
    rax = v22862;

    // 0x181534036: mov rcx, rax
    rcx = v22871;

    // 0x18153403d: mov r8, rax
    r8 = v22871;

    // 0x181534060: or rax, rdx
    rax = v22855;

    // 0x181534076: mov r14, rbx
    r14 = v21111;

    // 0x181534115: mov rdi, rax
    rdi = v23230;

    // 0x181534118: xor rdi, rdx
    rdi = v23232;

    // 0x18153411f: mov rcx, rdi
    rcx = v23243;

    // 0x181534126: mov rsi, rdi
    rsi = v23243;

    // 0x18153413a: mov r9, rax
    r9 = v23230;

    // 0x18153413d: xor r9, r8
    r9 = v23272;

    // 0x181534144: mov rcx, r9
    rcx = v23283;

    // 0x18153414b: mov r10, r9
    r10 = v23283;

    // 0x18153417d: mov r8, rax
    r8 = v23230;

    // 0x181534180: xor r8, rdx
    r8 = v23350;

    // 0x181534187: mov rcx, r8
    rcx = v23361;

    // 0x18153418e: mov r9, r8
    r9 = v23361;

    // 0x181534195: shr r9, cl
    r9 = v23376;

    // 0x1815341af: or rdx, rdi
    rdx = v23343;

    // 0x1815341bc: xor rax, rdi
    rax = v23424;

    // 0x1815341c3: mov rcx, rax
    rcx = v23433;

    // 0x1815341ca: mov r8, rax
    r8 = v23433;

    // 0x1815341ed: or rax, rdx
    rax = v23417;

    // 0x1815341f7: mov r10, r13
    r10 = v22358;

    // 0x1815341fa: mov r15, r13
    r15 = v22358;

    // 0x1815341fd: shr r15, 0x20
    r15 = 0x0;

    // 0x181534201: mov r11, r12
    r11 = v21677;

    // 0x181534204: mov rcx, r12
    rcx = v21677;

    // 0x181534211: mov rax, rbx
    rax = v21111;

    // 0x18153421f: mov r9, qword ptr [rbp - 0x28]
    r9 = v19478;

    // 0x181534223: mov rdi, r9
    rdi = v23567;

    // 0x181534230: mov r8, r13
    r8 = v22358;

    // 0x181534233: shr r8, 0x23
    r8 = 0x0;

    // 0x181534237: mov rax, r12
    rax = v21677;

    // 0x181534248: and r13b, 7
    r13 = 0x0;

    // 0x18153424c: mov rdx, rbx
    rdx = v21111;

    // 0x18153425a: mov rdx, r9
    rdx = v23567;

    // 0x181534265: setne r12b
    r12 = 0x0;

    // 0x18153426f: seta r9b
    r9 = 0x0;

    // 0x181534284: or al, cl
    rax = 0x0;

    // 0x18153428b: shr r10, 0x26
    r10 = 0x0;

    // 0x181534293: mov rsi, r11
    rsi = v23527;

    // 0x181534296: shr rsi, 0x26
    rsi = 0x0;

    // 0x18153429a: shr r14, 0x26
    r14 = 0x0;

    // 0x18153429e: mov r11, qword ptr [rbp - 0x28]
    r11 = v19478;

    // 0x1815342a2: mov rcx, r11
    rcx = v23778;

    // 0x1815342a5: shr rcx, 0x26
    rcx = 0x0;

    // 0x1815342ba: or dil, bl
    rdi = 0x0;

    // 0x1815342c0: setne dl
    rdx = 0x0;

    // 0x1815342cb: add bl, cl
    rbx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t539;
    *(uint8_t*)0x7fff001fee4e = t540;
    *(uint8_t*)0x7fff001fee4d = t541;
    *(uint8_t*)0x7fff001fee4c = t542;
    *(uint8_t*)0x7fff001fee4b = t543;
    *(uint8_t*)0x7fff001fee4a = t544;
    *(uint8_t*)0x7fff001fee49 = t545;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t546;
    *(uint8_t*)0x7fff001fee7e = t547;
    *(uint8_t*)0x7fff001fee7d = t548;
    *(uint8_t*)0x7fff001fee7c = t549;
    *(uint8_t*)0x7fff001fee7b = t550;
    *(uint8_t*)0x7fff001fee7a = t551;
    *(uint8_t*)0x7fff001fee79 = t552;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t553;
    *(uint8_t*)0x7fff001fee26 = t554;
    *(uint8_t*)0x7fff001fee25 = t555;
    *(uint8_t*)0x7fff001fee24 = t556;
    *(uint8_t*)0x7fff001fee23 = t557;
    *(uint8_t*)0x7fff001fee22 = t558;
    *(uint8_t*)0x7fff001fee21 = t559;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t560;
    *(uint8_t*)0x7fff001feebe = t561;
    *(uint8_t*)0x7fff001feebd = t562;
    *(uint8_t*)0x7fff001feebc = t563;
    *(uint8_t*)0x7fff001feebb = t564;
    *(uint8_t*)0x7fff001feeba = t565;
    *(uint8_t*)0x7fff001feeb9 = t566;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t567;
    *(uint8_t*)0x7fff001feec6 = t568;
    *(uint8_t*)0x7fff001feec5 = t569;
    *(uint8_t*)0x7fff001feec4 = t570;
    *(uint8_t*)0x7fff001feec3 = t571;
    *(uint8_t*)0x7fff001feec2 = t572;
    *(uint8_t*)0x7fff001feec1 = t573;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t574;
    *(uint8_t*)0x7fff001feee6 = t575;
    *(uint8_t*)0x7fff001feee5 = t576;
    *(uint8_t*)0x7fff001feee4 = t577;
    *(uint8_t*)0x7fff001feee3 = t578;
    *(uint8_t*)0x7fff001feee2 = t579;
    *(uint8_t*)0x7fff001feee1 = t580;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t581;
    *(uint8_t*)0x7fff001feefe = t582;
    *(uint8_t*)0x7fff001feefd = t583;
    *(uint8_t*)0x7fff001feefc = t584;
    *(uint8_t*)0x7fff001feefb = t585;
    *(uint8_t*)0x7fff001feefa = t586;
    *(uint8_t*)0x7fff001feef9 = t587;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t588;
    *(uint8_t*)0x7fff001fef0e = t589;
    *(uint8_t*)0x7fff001fef0d = t590;
    *(uint8_t*)0x7fff001fef0c = t591;
    *(uint8_t*)0x7fff001fef0b = t592;
    *(uint8_t*)0x7fff001fef0a = t593;
    *(uint8_t*)0x7fff001fef09 = t594;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t595;
    *(uint8_t*)0x7fff001fef36 = t596;
    *(uint8_t*)0x7fff001fef35 = t597;
    *(uint8_t*)0x7fff001fef34 = t598;
    *(uint8_t*)0x7fff001fef33 = t599;
    *(uint8_t*)0x7fff001fef32 = t600;
    *(uint8_t*)0x7fff001fef31 = t601;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t602;
    *(uint8_t*)0x7fff001fef66 = t603;
    *(uint8_t*)0x7fff001fef65 = t604;
    *(uint8_t*)0x7fff001fef64 = t605;
    *(uint8_t*)0x7fff001fef63 = t606;
    *(uint8_t*)0x7fff001fef62 = t607;
    *(uint8_t*)0x7fff001fef61 = t608;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t609;
    *(uint8_t*)0x7fff001fef7e = t610;
    *(uint8_t*)0x7fff001fef7d = t611;
    *(uint8_t*)0x7fff001fef7c = t612;
    *(uint8_t*)0x7fff001fef7b = t613;
    *(uint8_t*)0x7fff001fef7a = t614;
    *(uint8_t*)0x7fff001fef79 = t615;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t616;
    *(uint8_t*)0x7fff001fefbe = t617;
    *(uint8_t*)0x7fff001fefbd = t618;
    *(uint8_t*)0x7fff001fefbc = t619;
    *(uint8_t*)0x7fff001fefbb = t620;
    *(uint8_t*)0x7fff001fefba = t621;
    *(uint8_t*)0x7fff001fefb9 = t622;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f10db: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814e751f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814e7530: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816d1913: push rbp
    *(uint8_t*)0x7fff001fee37 = t616;
    *(uint8_t*)0x7fff001fee36 = t617;
    *(uint8_t*)0x7fff001fee35 = t618;
    *(uint8_t*)0x7fff001fee34 = t619;
    *(uint8_t*)0x7fff001fee33 = t620;
    *(uint8_t*)0x7fff001fee32 = t621;
    *(uint8_t*)0x7fff001fee31 = t622;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816d1922: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1816d1949: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xd8;
    *(uint8_t*)0x7fff001fece6 = 0x40;
    *(uint8_t*)0x7fff001fece5 = 0x19;
    *(uint8_t*)0x7fff001fece4 = 0x30;
    *(uint8_t*)0x7fff001fece3 = 0xed;
    *(uint8_t*)0x7fff001fece2 = 0x30;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2811;

    // 0x1816d195a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x46f78fda41d096df;

    // 0x1816d1971: cmp r10, rax
    *(bytes<0>*)<sym> = 0x46f78fda41d096e0;

    // 0x1816d197a: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2864;

    // 0x1816d19b8: mov qword ptr [rbp - 0x168], r9
    *(uint64_t*)0x7fff001fecc8 = v2933;

    // 0x1816d19ce: mov qword ptr [rbp - 0x170], r8
    *(uint64_t*)0x7fff001fecc0 = v2960;

    // 0x1816d19d9: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v2979;

    // 0x1816d19f3: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t623;
    *(uint8_t*)0x7fff001fedb6 = t624;
    *(uint8_t*)0x7fff001fedb5 = t625;
    *(uint8_t*)0x7fff001fedb4 = t626;
    *(uint8_t*)0x7fff001fedb3 = t627;
    *(uint8_t*)0x7fff001fedb2 = t628;
    *(uint8_t*)0x7fff001fedb1 = t629;
    *(uint64_t*)0x7fff001fedb0 = v3004;

    // 0x1816d19fc: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t630;
    *(uint8_t*)0x7fff001fed1e = t631;
    *(uint8_t*)0x7fff001fed1d = t632;
    *(uint8_t*)0x7fff001fed1c = t633;
    *(uint8_t*)0x7fff001fed1b = t634;
    *(uint8_t*)0x7fff001fed1a = t635;
    *(uint8_t*)0x7fff001fed19 = t636;
    *(uint64_t*)0x7fff001fed18 = v3017;

    // 0x1816d1a08: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3030;

    // 0x1816d1a14: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t637;
    *(uint8_t*)0x7fff001fed0e = t638;
    *(uint8_t*)0x7fff001fed0d = t639;
    *(uint8_t*)0x7fff001fed0c = t640;
    *(uint8_t*)0x7fff001fed0b = t641;
    *(uint8_t*)0x7fff001fed0a = t642;
    *(uint8_t*)0x7fff001fed09 = t643;
    *(uint64_t*)0x7fff001fed08 = v3043;

    // 0x1816d1a23: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t644;
    *(uint8_t*)0x7fff001fed06 = t645;
    *(uint8_t*)0x7fff001fed05 = t646;
    *(uint8_t*)0x7fff001fed04 = t647;
    *(uint8_t*)0x7fff001fed03 = t648;
    *(uint8_t*)0x7fff001fed02 = t649;
    *(uint8_t*)0x7fff001fed01 = t650;
    *(uint64_t*)0x7fff001fed00 = v3056;

    // 0x1816d1a32: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t651;
    *(uint8_t*)0x7fff001fedce = t652;
    *(uint8_t*)0x7fff001fedcd = t653;
    *(uint8_t*)0x7fff001fedcc = t654;
    *(uint8_t*)0x7fff001fedcb = t655;
    *(uint8_t*)0x7fff001fedca = t656;
    *(uint8_t*)0x7fff001fedc9 = t657;
    *(uint64_t*)0x7fff001fedc8 = v3069;

    // 0x1816d1a3e: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t658;
    *(uint8_t*)0x7fff001fecfe = t659;
    *(uint8_t*)0x7fff001fecfd = t660;
    *(uint8_t*)0x7fff001fecfc = t661;
    *(uint8_t*)0x7fff001fecfb = t662;
    *(uint8_t*)0x7fff001fecfa = t663;
    *(uint8_t*)0x7fff001fecf9 = t664;
    *(uint64_t*)0x7fff001fecf8 = v3082;

    // 0x1816d1a4d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t665;
    *(uint8_t*)0x7fff001fedfe = t666;
    *(uint8_t*)0x7fff001fedfd = t667;
    *(uint8_t*)0x7fff001fedfc = t668;
    *(uint8_t*)0x7fff001fedfb = t669;
    *(uint8_t*)0x7fff001fedfa = t670;
    *(uint8_t*)0x7fff001fedf9 = t671;
    *(uint64_t*)0x7fff001fedf8 = v3095;

    // 0x1816d1a59: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3108;

    // 0x1816d1a68: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t672;
    *(uint8_t*)0x7fff001fed86 = t673;
    *(uint8_t*)0x7fff001fed85 = t674;
    *(uint8_t*)0x7fff001fed84 = t675;
    *(uint8_t*)0x7fff001fed83 = t676;
    *(uint8_t*)0x7fff001fed82 = t677;
    *(uint8_t*)0x7fff001fed81 = t678;
    *(uint64_t*)0x7fff001fed80 = v3121;

    // 0x1816d1a77: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t679;
    *(uint8_t*)0x7fff001fecf6 = t680;
    *(uint8_t*)0x7fff001fecf5 = t681;
    *(uint8_t*)0x7fff001fecf4 = t682;
    *(uint8_t*)0x7fff001fecf3 = t683;
    *(uint8_t*)0x7fff001fecf2 = t684;
    *(uint8_t*)0x7fff001fecf1 = t685;
    *(uint64_t*)0x7fff001fecf0 = v3134;

    // 0x1816d1a86: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3147;

    // 0x1816d1a95: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3160;

    // 0x1816d1aa4: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3173;

    // 0x1816d1aab: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x1816d1ac4: movdqu xmmword ptr [rdx + rax], xmm0
    *(uint128_t*)0x7fff001feca0 = 0x783699598dee5f6c;

    // 0x1816d1ae9: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t686;
    *(uint8_t*)0x7fff001fee26 = t687;
    *(uint8_t*)0x7fff001fee25 = t688;
    *(uint8_t*)0x7fff001fee24 = t689;
    *(uint8_t*)0x7fff001fee23 = t690;
    *(uint8_t*)0x7fff001fee22 = t691;
    *(uint8_t*)0x7fff001fee21 = t692;
    *(uint64_t*)0x7fff001fee20 = v3241;

    // 0x1816d1b04: cmp r10, r9
    *(bytes<0>*)<sym> = 0x15cae2ab51c52653;

    // 0x1816d1b18: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x15cae2ab51c52654;

    // 0x1816d1b25: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3300;

    // 0x1816d1b3c: mov r9d, r14d
    *(bytes<0>*)<sym> = t693;

    // 0x1816d1bc6: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3463;

    // 0x1816d1bd1: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3482;

    // 0x1816d1bf1: cmp r11d, 1
    *(bytes<0>*)<sym> = 0x1a093;

    // 0x1816d1bfd: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0xfffe5f6c;

    // 0x1816d1c0d: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v3594;

    // 0x1816d1c48: cmp r12, r9
    *(bytes<0>*)<sym> = 0xd8ecfa3e71573f70;

    // 0x1816d1c6c: cmp r9, rax
    *(bytes<0>*)<sym> = t694;

    // 0x1816d1c6f: adc r14d, 0
    *(bytes<0>*)<sym> = t695;

    // 0x1816d1cc1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3835;

    // 0x1816d1ce5: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3875;

    // 0x1816d1d13: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3935;

    // 0x1816d1d41: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3995;

    // 0x1816d1d69: mov qword ptr [rbp - 0x108], r13
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x1816d1d73: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4064;

    // 0x1816d1dfa: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v3670;

    // 0x1816d1e12: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v4242;

    // 0x1816d1e5f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t696;
    *(uint8_t*)0x7fff001fee26 = t697;
    *(uint8_t*)0x7fff001fee25 = t698;
    *(uint8_t*)0x7fff001fee24 = t699;
    *(uint8_t*)0x7fff001fee23 = t700;
    *(uint8_t*)0x7fff001fee22 = t701;
    *(uint8_t*)0x7fff001fee21 = t702;
    *(uint64_t*)0x7fff001fee20 = v4350;

    // 0x1816d1f47: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xa3;
    *(uint8_t*)0x7fff001fedee = 0xc3;
    *(uint8_t*)0x7fff001feded = 0x97;
    *(uint8_t*)0x7fff001fedec = 0xef;
    *(uint64_t*)0x7fff001fede8 = v3856;

    // 0x1816d1f52: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v4629;

    // 0x1816d1f66: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint64_t*)0x7fff001fede0 = v4650;

    // 0x1816d1f70: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t703;
    *(uint8_t*)0x7fff001fed26 = t704;
    *(uint8_t*)0x7fff001fed25 = t705;
    *(uint8_t*)0x7fff001fed24 = t706;
    *(uint8_t*)0x7fff001fed23 = t707;
    *(uint8_t*)0x7fff001fed22 = t708;
    *(uint8_t*)0x7fff001fed21 = t709;
    *(uint64_t*)0x7fff001fed20 = v4671;

    // 0x1816d1fc6: cmp r11, rax
    *(bytes<0>*)<sym> = t710;

    // 0x1816d1fdb: mov dword ptr [rdx + rcx], eax
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1816d1ff6: and r9d, esi
    *(bytes<0>*)<sym> = t711;

    // 0x1816d1ff9: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t712;
    *(uint8_t*)0x7fff001fed46 = t713;
    *(uint8_t*)0x7fff001fed45 = t714;
    *(uint8_t*)0x7fff001fed44 = t715;
    *(uint8_t*)0x7fff001fed43 = t716;
    *(uint8_t*)0x7fff001fed42 = t717;
    *(uint8_t*)0x7fff001fed41 = t718;
    *(uint64_t*)0x7fff001fed40 = v4805;

    // 0x1816d2068: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4935;

    // 0x1816d208f: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v4983;

    // 0x1816d20d6: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x7f;
    *(uint8_t*)0x7fff001ff044 = 0xff;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x1f;
    *(uint8_t*)0x7fff001ff041 = 0xf0;
    *(uint64_t*)0x7fff001ff040 = v5054;

    // 0x1816d20f1: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v5089;

    // 0x1816d210d: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v4869;

    // 0x1816d213a: mov qword ptr [rcx + r13], r15
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x7f;
    *(uint8_t*)0x7fff001ff03c = 0xff;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x1f;
    *(uint8_t*)0x7fff001ff039 = 0xf0;
    *(uint64_t*)0x7fff001ff038 = v5054;

    // 0x1816d2160: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5222;

    // 0x1816d216d: mov dword ptr [rbp - 0x6c], eax
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1816d21a7: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001ff037 = t719;
    *(uint8_t*)0x7fff001ff036 = t720;
    *(uint8_t*)0x7fff001ff035 = t721;
    *(uint8_t*)0x7fff001ff034 = t722;
    *(uint8_t*)0x7fff001ff033 = t723;
    *(uint8_t*)0x7fff001ff032 = t724;
    *(uint8_t*)0x7fff001ff031 = t725;
    *(uint64_t*)0x7fff001ff030 = v5293;

    // 0x1816d21b5: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5319;

    // 0x1816d21d6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5367;

    // 0x1816d225e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5524;

    // 0x1816d2273: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb3094204dd903164;

    // 0x1816d22b6: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x1;
    *(uint8_t*)0x7fff001ff02b = 0x80;
    *(uint8_t*)0x7fff001ff02a = 0x22;
    *(uint8_t*)0x7fff001ff029 = 0x9d;
    *(uint64_t*)0x7fff001ff028 = v5610;

    // 0x1816d22d0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb5d54e8358c88b65;

    // 0x1816d230f: mov qword ptr [rcx + r14], r8
    *(uint8_t*)0x7fff001ff027 = t726;
    *(uint8_t*)0x7fff001ff026 = t727;
    *(uint8_t*)0x7fff001ff025 = t728;
    *(uint8_t*)0x7fff001ff024 = t729;
    *(uint8_t*)0x7fff001ff023 = t730;
    *(uint8_t*)0x7fff001ff022 = t731;
    *(uint8_t*)0x7fff001ff021 = t732;
    *(uint64_t*)0x7fff001ff020 = v5711;

    // 0x1816d231a: mov r14d, ebx
    *(bytes<0>*)<sym> = t733;

    // 0x1816d2332: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2ec873d9f76f6772;

    // 0x1816d2338: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1816d236a: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v5836;

    // 0x1816d2475: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6145;

    // 0x1816d24a2: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6200;

    // 0x1816d2520: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v6361;

    // 0x1816d252a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t734;
    *(uint8_t*)0x7fff001fee0e = t735;
    *(uint8_t*)0x7fff001fee0d = t736;
    *(uint8_t*)0x7fff001fee0c = t737;
    *(uint8_t*)0x7fff001fee0b = t738;
    *(uint8_t*)0x7fff001fee0a = t739;
    *(uint8_t*)0x7fff001fee09 = t740;
    *(uint64_t*)0x7fff001fee08 = v6385;

    // 0x1816d26f5: mov qword ptr [r15], r13
    *(uint8_t*)0x7fff001fee47 = t741;
    *(uint8_t*)0x7fff001fee46 = t742;
    *(uint8_t*)0x7fff001fee45 = t743;
    *(uint8_t*)0x7fff001fee44 = t744;
    *(uint8_t*)0x7fff001fee43 = t745;
    *(uint8_t*)0x7fff001fee42 = t746;
    *(uint8_t*)0x7fff001fee41 = t747;
    *(uint64_t*)0x7fff001fee40 = v6964;

    // 0x1816d26f8: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t748;
    *(uint8_t*)0x7fff001fee7e = t749;
    *(uint8_t*)0x7fff001fee7d = t750;
    *(uint8_t*)0x7fff001fee7c = t751;
    *(uint8_t*)0x7fff001fee7b = t752;
    *(uint8_t*)0x7fff001fee7a = t753;
    *(uint8_t*)0x7fff001fee79 = t754;
    *(uint64_t*)0x7fff001fee78 = v6573;

    // 0x1816d26fc: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t755;
    *(uint8_t*)0x7fff001feebe = t756;
    *(uint8_t*)0x7fff001feebd = t757;
    *(uint8_t*)0x7fff001feebc = t758;
    *(uint8_t*)0x7fff001feebb = t759;
    *(uint8_t*)0x7fff001feeba = t760;
    *(uint8_t*)0x7fff001feeb9 = t761;
    *(uint64_t*)0x7fff001feeb8 = v6696;

    // 0x1816d2700: mov qword ptr [r15 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t762;
    *(uint8_t*)0x7fff001feec6 = t763;
    *(uint8_t*)0x7fff001feec5 = t764;
    *(uint8_t*)0x7fff001feec4 = t765;
    *(uint8_t*)0x7fff001feec3 = t766;
    *(uint8_t*)0x7fff001feec2 = t767;
    *(uint8_t*)0x7fff001feec1 = t768;
    *(uint64_t*)0x7fff001feec0 = v6820;

    // 0x1816d2707: mov qword ptr [r15 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t769;
    *(uint8_t*)0x7fff001fef0e = t770;
    *(uint8_t*)0x7fff001fef0d = t771;
    *(uint8_t*)0x7fff001fef0c = t772;
    *(uint8_t*)0x7fff001fef0b = t773;
    *(uint8_t*)0x7fff001fef0a = t774;
    *(uint8_t*)0x7fff001fef09 = t775;
    *(uint64_t*)0x7fff001fef08 = v6901;

    // 0x1816d2733: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t776;
    *(uint8_t*)0x7fff001fef66 = t777;
    *(uint8_t*)0x7fff001fef65 = t778;
    *(uint8_t*)0x7fff001fef64 = t779;
    *(uint8_t*)0x7fff001fef63 = t780;
    *(uint8_t*)0x7fff001fef62 = t781;
    *(uint8_t*)0x7fff001fef61 = t782;
    *(uint64_t*)0x7fff001fef60 = v7067;

    // 0x1816d282a: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t783;
    *(uint8_t*)0x7fff001fefb6 = t784;
    *(uint8_t*)0x7fff001fefb5 = t785;
    *(uint8_t*)0x7fff001fefb4 = t786;
    *(uint8_t*)0x7fff001fefb3 = t787;
    *(uint8_t*)0x7fff001fefb2 = t788;
    *(uint8_t*)0x7fff001fefb1 = t789;
    *(uint64_t*)0x7fff001fefb0 = v7324;

    // 0x1816d28ce: mov qword ptr [r15 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v7508;

    // 0x1816d28d5: mov qword ptr [r15 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7516;

    // 0x1816d2944: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t790;
    *(uint8_t*)0x7fff001fefde = t791;
    *(uint8_t*)0x7fff001fefdd = t792;
    *(uint8_t*)0x7fff001fefdc = t793;
    *(uint8_t*)0x7fff001fefdb = t794;
    *(uint8_t*)0x7fff001fefda = t795;
    *(uint8_t*)0x7fff001fefd9 = t796;
    *(uint64_t*)0x7fff001fefd8 = v7638;

    // 0x1816d295c: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x3;
    *(uint8_t*)0x7fff001fefe6 = 0xb1;
    *(uint8_t*)0x7fff001fefe5 = 0x30;
    *(uint8_t*)0x7fff001fefe4 = 0x9;
    *(uint8_t*)0x7fff001fefe3 = 0xc6;
    *(uint8_t*)0x7fff001fefe2 = 0x60;
    *(uint8_t*)0x7fff001fefe1 = 0xec;
    *(uint64_t*)0x7fff001fefe0 = v7667;

    // 0x1803cad40: call 0x1800475f3
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xad;
    *(uint64_t*)0x7fff001feff8 = 0x1803cad45;

    // 0x18039bc87: call 0x180390136
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x80;
    *(uint8_t*)0x7fff001fee32 = 0x39;
    *(uint8_t*)0x7fff001fee31 = 0xbc;
    *(uint64_t*)0x7fff001fee30 = 0x18039bc8c;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee47 = t797;
    *(uint8_t*)0x7fff001fee46 = t798;
    *(uint8_t*)0x7fff001fee45 = t799;
    *(uint8_t*)0x7fff001fee44 = t800;
    *(uint8_t*)0x7fff001fee43 = t801;
    *(uint8_t*)0x7fff001fee42 = t802;
    *(uint8_t*)0x7fff001fee41 = t803;
    *(uint64_t*)0x7fff001fee40 = v7924;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee2f = t804;
    *(uint8_t*)0x7fff001fee2e = t805;
    *(uint8_t*)0x7fff001fee2d = t806;
    *(uint8_t*)0x7fff001fee2c = t807;
    *(uint8_t*)0x7fff001fee2b = t808;
    *(uint8_t*)0x7fff001fee2a = t809;
    *(uint8_t*)0x7fff001fee29 = t810;
    *(uint64_t*)0x7fff001fee28 = v7978;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8052;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee77 = t811;
    *(uint8_t*)0x7fff001fee76 = t812;
    *(uint8_t*)0x7fff001fee75 = t813;
    *(uint8_t*)0x7fff001fee74 = t814;
    *(uint8_t*)0x7fff001fee73 = t815;
    *(uint8_t*)0x7fff001fee72 = t816;
    *(uint8_t*)0x7fff001fee71 = t817;
    *(uint64_t*)0x7fff001fee70 = v7930;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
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

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee27 = t818;
    *(uint8_t*)0x7fff001fee26 = t819;
    *(uint8_t*)0x7fff001fee25 = t820;
    *(uint8_t*)0x7fff001fee24 = t821;
    *(uint8_t*)0x7fff001fee23 = t822;
    *(uint8_t*)0x7fff001fee22 = t823;
    *(uint8_t*)0x7fff001fee21 = t824;
    *(uint64_t*)0x7fff001fee20 = v8066;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee1f = t825;
    *(uint8_t*)0x7fff001fee1e = t826;
    *(uint8_t*)0x7fff001fee1d = t827;
    *(uint8_t*)0x7fff001fee1c = t828;
    *(uint8_t*)0x7fff001fee1b = t829;
    *(uint8_t*)0x7fff001fee1a = t830;
    *(uint8_t*)0x7fff001fee19 = t831;
    *(uint64_t*)0x7fff001fee18 = v7958;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x7f;
    *(uint8_t*)0x7fff001fee8a = 0xff;
    *(uint8_t*)0x7fff001fee89 = 0xb6;
    *(uint64_t*)0x7fff001fee88 = v8177;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feeb7 = t832;
    *(uint8_t*)0x7fff001feeb6 = t833;
    *(uint8_t*)0x7fff001feeb5 = t834;
    *(uint8_t*)0x7fff001feeb4 = t835;
    *(uint8_t*)0x7fff001feeb3 = t836;
    *(uint8_t*)0x7fff001feeb2 = t837;
    *(uint8_t*)0x7fff001feeb1 = t838;
    *(uint64_t*)0x7fff001feeb0 = v7938;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feebf = t839;
    *(uint8_t*)0x7fff001feebe = t840;
    *(uint8_t*)0x7fff001feebd = t841;
    *(uint8_t*)0x7fff001feebc = t842;
    *(uint8_t*)0x7fff001feebb = t843;
    *(uint8_t*)0x7fff001feeba = t844;
    *(uint8_t*)0x7fff001feeb9 = t845;
    *(uint64_t*)0x7fff001feeb8 = v7940;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v7942;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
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

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feedf = t846;
    *(uint8_t*)0x7fff001feede = t847;
    *(uint8_t*)0x7fff001feedd = t848;
    *(uint8_t*)0x7fff001feedc = t849;
    *(uint8_t*)0x7fff001feedb = t850;
    *(uint8_t*)0x7fff001feeda = t851;
    *(uint8_t*)0x7fff001feed9 = t852;
    *(uint64_t*)0x7fff001feed8 = v7946;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feef7 = t853;
    *(uint8_t*)0x7fff001feef6 = t854;
    *(uint8_t*)0x7fff001feef5 = t855;
    *(uint8_t*)0x7fff001feef4 = t856;
    *(uint8_t*)0x7fff001feef3 = t857;
    *(uint8_t*)0x7fff001feef2 = t858;
    *(uint8_t*)0x7fff001feef1 = t859;
    *(uint64_t*)0x7fff001feef0 = v7950;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee2f = t860;
    *(uint8_t*)0x7fff001fee2e = t861;
    *(uint8_t*)0x7fff001fee2d = t862;
    *(uint8_t*)0x7fff001fee2c = t863;
    *(uint8_t*)0x7fff001fee2b = t864;
    *(uint8_t*)0x7fff001fee2a = t865;
    *(uint8_t*)0x7fff001fee29 = t866;
    *(uint64_t*)0x7fff001fee28 = v8193;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x7f;
    *(uint8_t*)0x7fff001feefc = 0xff;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x1f;
    *(uint8_t*)0x7fff001feef9 = 0xef;
    *(uint64_t*)0x7fff001feef8 = v8341;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef07 = t867;
    *(uint8_t*)0x7fff001fef06 = t868;
    *(uint8_t*)0x7fff001fef05 = t869;
    *(uint8_t*)0x7fff001fef04 = t870;
    *(uint8_t*)0x7fff001fef03 = t871;
    *(uint8_t*)0x7fff001fef02 = t872;
    *(uint8_t*)0x7fff001fef01 = t873;
    *(uint64_t*)0x7fff001fef00 = v7952;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef2f = t874;
    *(uint8_t*)0x7fff001fef2e = t875;
    *(uint8_t*)0x7fff001fef2d = t876;
    *(uint8_t*)0x7fff001fef2c = t877;
    *(uint8_t*)0x7fff001fef2b = t878;
    *(uint8_t*)0x7fff001fef2a = t879;
    *(uint8_t*)0x7fff001fef29 = t880;
    *(uint64_t*)0x7fff001fef28 = v8190;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x60;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x4;
    *(uint64_t*)0x7fff001fef30 = v7960;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef5f = t881;
    *(uint8_t*)0x7fff001fef5e = t882;
    *(uint8_t*)0x7fff001fef5d = t883;
    *(uint8_t*)0x7fff001fef5c = t884;
    *(uint8_t*)0x7fff001fef5b = t885;
    *(uint8_t*)0x7fff001fef5a = t886;
    *(uint8_t*)0x7fff001fef59 = t887;
    *(uint64_t*)0x7fff001fef58 = v7966;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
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

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef77 = t888;
    *(uint8_t*)0x7fff001fef76 = t889;
    *(uint8_t*)0x7fff001fef75 = t890;
    *(uint8_t*)0x7fff001fef74 = t891;
    *(uint8_t*)0x7fff001fef73 = t892;
    *(uint8_t*)0x7fff001fef72 = t893;
    *(uint8_t*)0x7fff001fef71 = t894;
    *(uint64_t*)0x7fff001fef70 = v7970;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefaf = t895;
    *(uint8_t*)0x7fff001fefae = t896;
    *(uint8_t*)0x7fff001fefad = t897;
    *(uint8_t*)0x7fff001fefac = t898;
    *(uint8_t*)0x7fff001fefab = t899;
    *(uint8_t*)0x7fff001fefaa = t900;
    *(uint8_t*)0x7fff001fefa9 = t901;
    *(uint64_t*)0x7fff001fefa8 = v8354;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefb7 = t902;
    *(uint8_t*)0x7fff001fefb6 = t903;
    *(uint8_t*)0x7fff001fefb5 = t904;
    *(uint8_t*)0x7fff001fefb4 = t905;
    *(uint8_t*)0x7fff001fefb3 = t906;
    *(uint8_t*)0x7fff001fefb2 = t907;
    *(uint8_t*)0x7fff001fefb1 = t908;
    *(uint64_t*)0x7fff001fefb0 = v7980;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7984;

    // 0x18039bc96: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee38 = v8620;

    // 0x1801103e8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee3f = 0x72;
    *(uint8_t*)0x7fff001fee3e = 0x86;
    *(uint8_t*)0x7fff001fee3d = 0x5c;
    *(uint8_t*)0x7fff001fee3c = 0x25;
    *(uint8_t*)0x7fff001fee3b = 0xdb;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x56;
    *(uint64_t*)0x7fff001fee38 = v8653;

    // 0x1801103f9: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefd7 = 0x48;
    *(uint8_t*)0x7fff001fefd6 = 0xfb;
    *(uint8_t*)0x7fff001fefd5 = 0x79;
    *(uint8_t*)0x7fff001fefd4 = 0xf4;
    *(uint8_t*)0x7fff001fefd3 = 0xa7;
    *(uint8_t*)0x7fff001fefd2 = 0x95;
    *(uint8_t*)0x7fff001fefd1 = 0x6d;
    *(uint64_t*)0x7fff001fefd0 = v8674;

    // 0x181531808: push rbp
    *(uint8_t*)0x7fff001fee27 = t902;
    *(uint8_t*)0x7fff001fee26 = t903;
    *(uint8_t*)0x7fff001fee25 = t904;
    *(uint8_t*)0x7fff001fee24 = t905;
    *(uint8_t*)0x7fff001fee23 = t906;
    *(uint8_t*)0x7fff001fee22 = t907;
    *(uint8_t*)0x7fff001fee21 = t908;
    *(uint64_t*)0x7fff001fee20 = v7980;

    // 0x181531817: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec8f = 0x72;
    *(uint8_t*)0x7fff001fec8e = 0x86;
    *(uint8_t*)0x7fff001fec8d = 0x5c;
    *(uint8_t*)0x7fff001fec8c = 0x25;
    *(uint8_t*)0x7fff001fec8b = 0xdb;
    *(uint8_t*)0x7fff001fec8a = 0x48;
    *(uint8_t*)0x7fff001fec89 = 0x56;
    *(uint64_t*)0x7fff001fec88 = v8735;

    // 0x181531867: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x78578ee70d0ad014;

    // 0x18153186e: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedb8 = v8810;

    // 0x181531877: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed47 = t909;
    *(uint8_t*)0x7fff001fed46 = t910;
    *(uint8_t*)0x7fff001fed45 = t911;
    *(uint8_t*)0x7fff001fed44 = t912;
    *(uint8_t*)0x7fff001fed43 = t913;
    *(uint8_t*)0x7fff001fed42 = t914;
    *(uint8_t*)0x7fff001fed41 = t915;
    *(uint64_t*)0x7fff001fed40 = v8823;

    // 0x18153188a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xeaadea970cb75058;

    // 0x181531890: mov dword ptr [rbp - 0xc0], ebx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1815318a0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xeaadea970cb75057;

    // 0x1815318c1: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee00 = v8909;

    // 0x1815318ca: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fedf8 = v8922;

    // 0x1815318d3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedb7 = t916;
    *(uint8_t*)0x7fff001fedb6 = t917;
    *(uint8_t*)0x7fff001fedb5 = t918;
    *(uint8_t*)0x7fff001fedb4 = t919;
    *(uint8_t*)0x7fff001fedb3 = t920;
    *(uint8_t*)0x7fff001fedb2 = t921;
    *(uint8_t*)0x7fff001fedb1 = t922;
    *(uint64_t*)0x7fff001fedb0 = v8935;

    // 0x1815318dc: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x1;
    *(uint8_t*)0x7fff001feb8b = 0x7f;
    *(uint8_t*)0x7fff001feb8a = 0xff;
    *(uint8_t*)0x7fff001feb89 = 0xb6;
    *(uint64_t*)0x7fff001feb88 = v8948;

    // 0x1815318e8: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed77 = t923;
    *(uint8_t*)0x7fff001fed76 = t924;
    *(uint8_t*)0x7fff001fed75 = t925;
    *(uint8_t*)0x7fff001fed74 = t926;
    *(uint8_t*)0x7fff001fed73 = t927;
    *(uint8_t*)0x7fff001fed72 = t928;
    *(uint8_t*)0x7fff001fed71 = t929;
    *(uint64_t*)0x7fff001fed70 = v8961;

    // 0x1815318f7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001feda7 = t930;
    *(uint8_t*)0x7fff001feda6 = t931;
    *(uint8_t*)0x7fff001feda5 = t932;
    *(uint8_t*)0x7fff001feda4 = t933;
    *(uint8_t*)0x7fff001feda3 = t934;
    *(uint8_t*)0x7fff001feda2 = t935;
    *(uint8_t*)0x7fff001feda1 = t936;
    *(uint64_t*)0x7fff001feda0 = v8974;

    // 0x181531903: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed6f = t937;
    *(uint8_t*)0x7fff001fed6e = t938;
    *(uint8_t*)0x7fff001fed6d = t939;
    *(uint8_t*)0x7fff001fed6c = t940;
    *(uint8_t*)0x7fff001fed6b = t941;
    *(uint8_t*)0x7fff001fed6a = t942;
    *(uint8_t*)0x7fff001fed69 = t943;
    *(uint64_t*)0x7fff001fed68 = v8987;

    // 0x181531912: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed2f = t944;
    *(uint8_t*)0x7fff001fed2e = t945;
    *(uint8_t*)0x7fff001fed2d = t946;
    *(uint8_t*)0x7fff001fed2c = t947;
    *(uint8_t*)0x7fff001fed2b = t948;
    *(uint8_t*)0x7fff001fed2a = t949;
    *(uint8_t*)0x7fff001fed29 = t950;
    *(uint64_t*)0x7fff001fed28 = v9000;

    // 0x181531921: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001feda8 = v9013;

    // 0x18153192d: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001febf7 = t951;
    *(uint8_t*)0x7fff001febf6 = t952;
    *(uint8_t*)0x7fff001febf5 = t953;
    *(uint8_t*)0x7fff001febf4 = t954;
    *(uint8_t*)0x7fff001febf3 = t955;
    *(uint8_t*)0x7fff001febf2 = t956;
    *(uint8_t*)0x7fff001febf1 = t957;
    *(uint64_t*)0x7fff001febf0 = v9026;

    // 0x18153193c: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v9039;

    // 0x18153194b: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v9052;

    // 0x18153195a: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001fec97 = t958;
    *(uint8_t*)0x7fff001fec96 = t959;
    *(uint8_t*)0x7fff001fec95 = t960;
    *(uint8_t*)0x7fff001fec94 = t961;
    *(uint8_t*)0x7fff001fec93 = t962;
    *(uint8_t*)0x7fff001fec92 = t963;
    *(uint8_t*)0x7fff001fec91 = t964;
    *(uint64_t*)0x7fff001fec90 = v9065;

    // 0x181531969: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v9078;

    // 0x181531978: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v9091;

    // 0x181531987: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001fed98 = v9104;

    // 0x1815319c4: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed38 = v8891;

    // 0x1815319dd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x69fe5a6591384f7c;

    // 0x1815319e3: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed17 = 0x48;
    *(uint8_t*)0x7fff001fed16 = 0xfb;
    *(uint8_t*)0x7fff001fed15 = 0x79;
    *(uint8_t*)0x7fff001fed14 = 0xf4;
    *(uint8_t*)0x7fff001fed13 = 0xa7;
    *(uint8_t*)0x7fff001fed12 = 0x95;
    *(uint8_t*)0x7fff001fed11 = 0x6d;
    *(uint64_t*)0x7fff001fed10 = v8750;

    // 0x1815319f0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee18 = v9213;

    // 0x181531a01: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v9230;

    // 0x181531a1d: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedc0 = v8748;

    // 0x181531a25: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9271;

    // 0x181531a2e: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1feff8;

    // 0x181531a47: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed80 = v9326;

    // 0x181531a50: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x7ffe00;

    // 0x181531aad: mov eax, r10d
    *(bytes<0>*)<sym> = t965;

    // 0x181531ab0: and eax, 0x7ffffc
    *(bytes<0>*)<sym> = t966;

    // 0x181531ab8: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed33 = t967;
    *(uint8_t*)0x7fff001fed32 = t968;
    *(uint8_t*)0x7fff001fed31 = t969;
    *(uint32_t*)0x7fff001fed30 = v9447;

    // 0x181531abe: lea ecx, [rsi + r10]
    *(bytes<0>*)<sym> = t965;

    // 0x181531ac7: and ecx, eax
    *(bytes<0>*)<sym> = t970;

    // 0x181531ac9: mov qword ptr [rbp - 0x280], r12
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x7f;
    *(uint8_t*)0x7fff001feba4 = 0xff;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x1f;
    *(uint8_t*)0x7fff001feba1 = 0xee;
    *(uint64_t*)0x7fff001feba0 = v8616;

    // 0x181531ade: mov ebx, r14d
    *(bytes<0>*)<sym> = t971;

    // 0x181531ae1: and ebx, eax
    *(bytes<0>*)<sym> = t972;

    // 0x181531ae5: cmp r8d, ecx
    *(bytes<0>*)<sym> = t973;

    // 0x181531aec: add r12d, edi
    *(bytes<0>*)<sym> = t974;

    // 0x181531aef: lea r8d, [r12 + r14]
    *(bytes<0>*)<sym> = t975;

    // 0x181531afd: and edx, eax
    *(bytes<0>*)<sym> = t976;

    // 0x181531b0a: add esi, r8d
    *(bytes<0>*)<sym> = t977;

    // 0x181531b0f: cmp ebx, edx
    *(bytes<0>*)<sym> = t978;

    // 0x181531b16: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = t979;

    // 0x181531b20: and edx, edi
    *(bytes<0>*)<sym> = t980;

    // 0x181531b22: or edx, eax
    *(bytes<0>*)<sym> = t981;

    // 0x181531b24: add edx, esi
    *(bytes<0>*)<sym> = t982;

    // 0x181531b69: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedc8 = v9737;

    // 0x181531bc1: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1feff8;

    // 0x181531bdb: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x7ffe00;

    // 0x181531c0f: add r10d, eax
    *(bytes<0>*)<sym> = t965;

    // 0x181531c12: and r10d, r13d
    *(bytes<0>*)<sym> = t983;

    // 0x181531c20: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v9930;

    // 0x181531c2d: cmp dword ptr [rbp - 0xf0], r10d
    *(bytes<0>*)<sym> = t984;

    // 0x181531c37: add ecx, eax
    *(bytes<0>*)<sym> = t985;

    // 0x181531c39: add r14d, ecx
    *(bytes<0>*)<sym> = t986;

    // 0x181531c4a: add esi, r8d
    *(bytes<0>*)<sym> = t977;

    // 0x181531c4d: and edx, edi
    *(bytes<0>*)<sym> = t987;

    // 0x181531c51: cmp ebx, edx
    *(bytes<0>*)<sym> = t988;

    // 0x181531c59: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t989;

    // 0x181531c62: and edx, eax
    *(bytes<0>*)<sym> = t990;

    // 0x181531c64: or edx, edi
    *(bytes<0>*)<sym> = t991;

    // 0x181531c66: add edx, esi
    *(bytes<0>*)<sym> = t992;

    // 0x181531c8f: imul edx, dword ptr [rbp - 0x190], 0xcc9fa92d
    *(bytes<0>*)<sym> = t993;

    // 0x181531c99: mov dword ptr [rbp - 0x130], edx
    *(uint8_t*)0x7fff001fecf3 = t994;
    *(uint8_t*)0x7fff001fecf2 = t995;
    *(uint8_t*)0x7fff001fecf1 = t996;
    *(uint32_t*)0x7fff001fecf0 = v10164;

    // 0x181531c9f: imul ecx, edx
    *(bytes<0>*)<sym> = t997;

    // 0x181531ca2: add ecx, eax
    *(bytes<0>*)<sym> = t998;

    // 0x181531ca4: add ecx, 0xe50ff27
    *(bytes<0>*)<sym> = t999;

    // 0x181531cac: shr eax, 0x18
    *(bytes<0>*)<sym> = t1000;

    // 0x181531cb4: shr edx, 8
    *(bytes<0>*)<sym> = t1001;

    // 0x181531cc1: and esi, ecx
    *(bytes<0>*)<sym> = t1002;

    // 0x181531cc3: or esi, eax
    *(bytes<0>*)<sym> = t1003;

    // 0x181531cd8: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febcf = t1004;
    *(uint8_t*)0x7fff001febce = t1005;
    *(uint8_t*)0x7fff001febcd = t1006;
    *(uint8_t*)0x7fff001febcc = t1007;
    *(uint8_t*)0x7fff001febcb = t1008;
    *(uint8_t*)0x7fff001febca = t1009;
    *(uint8_t*)0x7fff001febc9 = t1010;
    *(uint64_t*)0x7fff001febc8 = v10236;

    // 0x181531ce6: shr edx, 0x16
    *(bytes<0>*)<sym> = t1011;

    // 0x181531ce9: and edx, 3
    *(bytes<0>*)<sym> = t1012;

    // 0x181531cec: mov qword ptr [rbp - 0x260], rdi
    *(uint8_t*)0x7fff001febc7 = t1013;
    *(uint8_t*)0x7fff001febc6 = t1014;
    *(uint8_t*)0x7fff001febc5 = t1015;
    *(uint8_t*)0x7fff001febc4 = t1016;
    *(uint8_t*)0x7fff001febc3 = t1017;
    *(uint8_t*)0x7fff001febc2 = t1018;
    *(uint8_t*)0x7fff001febc1 = t1019;
    *(uint64_t*)0x7fff001febc0 = v10225;

    // 0x181531cf3: lea ebx, [rdx + rdi*4]
    *(bytes<0>*)<sym> = t1020;

    // 0x181531cf9: shl edx, 0xa
    *(bytes<0>*)<sym> = t1021;

    // 0x181531cfc: and ebx, 0x3ff
    *(bytes<0>*)<sym> = t1022;

    // 0x181531d02: or ebx, edx
    *(bytes<0>*)<sym> = t1023;

    // 0x181531d07: shr edx, 0x15
    *(bytes<0>*)<sym> = t1024;

    // 0x181531d0a: and edx, 7
    *(bytes<0>*)<sym> = t1025;

    // 0x181531d0d: lea edx, [rdx + rdi*8]
    *(bytes<0>*)<sym> = t1026;

    // 0x181531d13: shl esi, 0xb
    *(bytes<0>*)<sym> = t1027;

    // 0x181531d1b: and edx, edi
    *(bytes<0>*)<sym> = t1028;

    // 0x181531d1d: or edx, esi
    *(bytes<0>*)<sym> = t1029;

    // 0x181531d2e: mov qword ptr [rbp - 0x278], r10
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v10414;

    // 0x181531d3d: and edi, esi
    *(bytes<0>*)<sym> = t1030;

    // 0x181531d3f: and eax, esi
    *(bytes<0>*)<sym> = t1030;

    // 0x181531d41: and ecx, esi
    *(bytes<0>*)<sym> = t1030;

    // 0x181531d4d: and r8d, esi
    *(bytes<0>*)<sym> = t1031;

    // 0x181531d56: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed48 = v10459;

    // 0x181531d5f: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181531d68: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181531d7b: shl ebx, 0xe
    *(bytes<0>*)<sym> = t1032;

    // 0x181531d7e: or ebx, ecx
    *(bytes<0>*)<sym> = t1033;

    // 0x181531d88: and r9d, eax
    *(bytes<0>*)<sym> = t1031;

    // 0x181531d8b: and r10d, eax
    *(bytes<0>*)<sym> = t1031;

    // 0x181531d94: mov dword ptr [rbp - 0x128], r11d
    *(uint8_t*)0x7fff001fecfb = t1034;
    *(uint8_t*)0x7fff001fecfa = t1035;
    *(uint8_t*)0x7fff001fecf9 = t1036;
    *(uint32_t*)0x7fff001fecf8 = v10190;

    // 0x181531daa: shr r11d, 3
    *(bytes<0>*)<sym> = t1037;

    // 0x181531db1: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181531dbc: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181531dcd: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181531dd8: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181531df2: movzx edx, al
    *(bytes<0>*)<sym> = t1038;
    *(bytes<0>*)<sym> = t1039;

    // 0x181531df5: shl edx, 0x1c
    *(bytes<0>*)<sym> = t1040;

    // 0x181531df8: and r15d, 0xfffffff
    *(bytes<0>*)<sym> = t1041;

    // 0x181531e2b: or r15d, edx
    *(bytes<0>*)<sym> = t1042;

    // 0x181531e2e: mov dword ptr [rbp - 0x12c], r15d
    *(uint8_t*)0x7fff001fecf7 = t1043;
    *(uint8_t*)0x7fff001fecf6 = t1044;
    *(uint8_t*)0x7fff001fecf5 = t1045;
    *(uint8_t*)0x7fff001fecf4 = t1046;
    *(uint32_t*)0x7fff001fecf4 = v10829;

    // 0x181531f31: cmp r8, rcx
    *(bytes<0>*)<sym> = t1047;

    // 0x181531f3c: and ecx, eax
    *(bytes<0>*)<sym> = t1048;

    // 0x181532005: mov qword ptr [rbp - 0x268], rsi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v11361;

    // 0x181532019: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fec9f = t1049;
    *(uint8_t*)0x7fff001fec9e = t1050;
    *(uint8_t*)0x7fff001fec9d = t1051;
    *(uint8_t*)0x7fff001fec9c = t1052;
    *(uint8_t*)0x7fff001fec9b = t1053;
    *(uint8_t*)0x7fff001fec9a = t1054;
    *(uint8_t*)0x7fff001fec99 = t1055;
    *(uint64_t*)0x7fff001fec98 = v11201;

    // 0x18153202b: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001fed30 = v11408;

    // 0x181532075: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcb6d3715642a71a0;

    // 0x1815320ad: mov qword ptr [rbp - 0x270], rsi
    *(uint8_t*)0x7fff001febb7 = 0x8e;
    *(uint8_t*)0x7fff001febb6 = 0x8c;
    *(uint8_t*)0x7fff001febb5 = 0x91;
    *(uint8_t*)0x7fff001febb4 = 0x1d;
    *(uint8_t*)0x7fff001febb3 = 0x34;
    *(uint8_t*)0x7fff001febb2 = 0xbe;
    *(uint8_t*)0x7fff001febb1 = 0xb2;
    *(uint64_t*)0x7fff001febb0 = v11569;

    // 0x1815320ff: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11661;

    // 0x1815321c8: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001fed98 = v11898;

    // 0x1815321f5: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v11955;

    // 0x181532238: mov qword ptr [rbp - 0x250], rdi
    *(uint8_t*)0x7fff001febd7 = t1056;
    *(uint8_t*)0x7fff001febd6 = t1057;
    *(uint8_t*)0x7fff001febd5 = t1058;
    *(uint8_t*)0x7fff001febd4 = t1059;
    *(uint8_t*)0x7fff001febd3 = t1060;
    *(uint8_t*)0x7fff001febd2 = t1061;
    *(uint8_t*)0x7fff001febd1 = t1062;
    *(uint64_t*)0x7fff001febd0 = v12039;

    // 0x181532258: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v12085;

    // 0x181532267: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12107;

    // 0x1815322f8: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12257;

    // 0x181532310: cmp r14, rax
    *(bytes<0>*)<sym> = t1063;

    // 0x181532354: cmp r8, rax
    *(bytes<0>*)<sym> = t1064;

    // 0x181532398: cmp r8, rax
    *(bytes<0>*)<sym> = t1065;

    // 0x1815323fd: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febef = t1066;
    *(uint8_t*)0x7fff001febee = t1067;
    *(uint8_t*)0x7fff001febed = t1068;
    *(uint8_t*)0x7fff001febec = t1069;
    *(uint8_t*)0x7fff001febeb = t1070;
    *(uint8_t*)0x7fff001febea = t1071;
    *(uint8_t*)0x7fff001febe9 = t1072;
    *(uint64_t*)0x7fff001febe8 = v12549;

    // 0x18153241f: mov ecx, r15d
    *(bytes<0>*)<sym> = t1073;

    // 0x181532427: movzx ecx, cl
    *(bytes<0>*)<sym> = t1074;
    *(bytes<0>*)<sym> = t1075;

    // 0x181532434: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12623;

    // 0x18153244b: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed37 = t1076;
    *(uint8_t*)0x7fff001fed36 = t1077;
    *(uint8_t*)0x7fff001fed35 = t1078;
    *(uint8_t*)0x7fff001fed34 = t1079;
    *(uint8_t*)0x7fff001fed33 = t1080;
    *(uint8_t*)0x7fff001fed32 = t1081;
    *(uint8_t*)0x7fff001fed31 = t1082;
    *(uint64_t*)0x7fff001fed30 = v12657;

    // 0x18153247e: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec0f = t1083;
    *(uint8_t*)0x7fff001fec0e = t1084;
    *(uint8_t*)0x7fff001fec0d = t1085;
    *(uint8_t*)0x7fff001fec0c = t1086;
    *(uint8_t*)0x7fff001fec0b = t1087;
    *(uint8_t*)0x7fff001fec0a = t1088;
    *(uint8_t*)0x7fff001fec09 = t1089;
    *(uint64_t*)0x7fff001fec08 = v12723;

    // 0x1815324ae: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec07 = t1090;
    *(uint8_t*)0x7fff001fec06 = t1091;
    *(uint8_t*)0x7fff001fec05 = t1092;
    *(uint8_t*)0x7fff001fec04 = t1093;
    *(uint8_t*)0x7fff001fec03 = t1094;
    *(uint8_t*)0x7fff001fec02 = t1095;
    *(uint8_t*)0x7fff001fec01 = t1096;
    *(uint64_t*)0x7fff001fec00 = v12783;

    // 0x1815324b8: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecaf = t1097;
    *(uint8_t*)0x7fff001fecae = t1098;
    *(uint8_t*)0x7fff001fecad = t1099;
    *(uint8_t*)0x7fff001fecac = t1100;
    *(uint8_t*)0x7fff001fecab = t1101;
    *(uint8_t*)0x7fff001fecaa = t1102;
    *(uint8_t*)0x7fff001feca9 = t1103;
    *(uint64_t*)0x7fff001feca8 = v12798;

    // 0x1815324d9: mov edx, eax
    *(bytes<0>*)<sym> = t1104;

    // 0x1815324e0: and edx, ecx
    *(bytes<0>*)<sym> = t1105;

    // 0x1815324e6: lea r13d, [rax + rsi]
    *(bytes<0>*)<sym> = t1106;

    // 0x1815324ea: and r13d, ecx
    *(bytes<0>*)<sym> = t1107;

    // 0x1815324f4: mov edi, esi
    *(bytes<0>*)<sym> = t1108;

    // 0x1815324f6: and edi, ecx
    *(bytes<0>*)<sym> = t1109;

    // 0x1815324ff: cmp edx, r13d
    *(bytes<0>*)<sym> = t1110;

    // 0x18153250c: add edx, ecx
    *(bytes<0>*)<sym> = t1111;

    // 0x18153250e: add esi, edx
    *(bytes<0>*)<sym> = t1112;

    // 0x181532520: add eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t1113;

    // 0x181532526: and edx, ebx
    *(bytes<0>*)<sym> = t1114;

    // 0x18153252a: cmp edi, edx
    *(bytes<0>*)<sym> = t1115;

    // 0x181532532: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t1116;

    // 0x18153253c: and edx, ecx
    *(bytes<0>*)<sym> = t1117;

    // 0x18153253e: or edx, esi
    *(bytes<0>*)<sym> = t1118;

    // 0x181532540: add edx, eax
    *(bytes<0>*)<sym> = t1119;

    // 0x18153256a: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001febff = t1120;
    *(uint8_t*)0x7fff001febfe = t1121;
    *(uint8_t*)0x7fff001febfd = t1122;
    *(uint8_t*)0x7fff001febfc = t1123;
    *(uint8_t*)0x7fff001febfb = t1124;
    *(uint8_t*)0x7fff001febfa = t1125;
    *(uint8_t*)0x7fff001febf9 = t1126;
    *(uint64_t*)0x7fff001febf8 = v13059;

    // 0x18153258a: mov byte ptr [rbp - 0x17], al
    *(uint8_t*)0x7fff001fee09 = 0x0;

    // 0x1815325a6: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815325ae: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815325bc: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v13186;

    // 0x1815325e3: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815325ea: mov r8d, edi
    *(bytes<0>*)<sym> = t1127;

    // 0x1815325f0: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815325fe: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532614: mov byte ptr [rbp - 0x16], r8b
    *(uint8_t*)0x7fff001fee0a = 0x0;

    // 0x181532618: mov eax, r8d
    *(bytes<0>*)<sym> = t1128;

    // 0x18153270c: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v13636;

    // 0x18153272b: mov dword ptr [rbp - 0x124], edx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x181532748: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532753: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532761: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v13778;

    // 0x181532782: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532792: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153279d: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815327b4: mov byte ptr [rbp - 0x15], dl
    *(uint8_t*)0x7fff001fee0b = 0x0;

    // 0x1815328b2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v14219;

    // 0x1815328ee: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815328f4: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532922: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532934: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153293a: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815329cc: mov qword ptr [rbp - 0x1d8], r11
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v14529;

    // 0x181532a4f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14806;

    // 0x181532a8c: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532a94: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532abe: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532ac9: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532ad5: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532b63: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v15126;

    // 0x181532bf0: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v15403;

    // 0x181532c07: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0xff;
    *(uint8_t*)0x7fff001fec32 = 0xff;
    *(uint8_t*)0x7fff001fec31 = 0xff;
    *(uint64_t*)0x7fff001fec30 = v15434;

    // 0x181532c75: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v15556;

    // 0x181532ca2: movzx eax, al
    *(bytes<0>*)<sym> = t1129;
    *(bytes<0>*)<sym> = t1130;

    // 0x181532cec: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v15658;

    // 0x181532d00: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v15739;

    // 0x181532d0a: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v15758;

    // 0x181532d2d: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed3f = t1131;
    *(uint8_t*)0x7fff001fed3e = t1132;
    *(uint8_t*)0x7fff001fed3d = t1133;
    *(uint8_t*)0x7fff001fed3c = t1134;
    *(uint8_t*)0x7fff001fed3b = t1135;
    *(uint8_t*)0x7fff001fed3a = t1136;
    *(uint8_t*)0x7fff001fed39 = t1137;
    *(uint64_t*)0x7fff001fed38 = v15795;

    // 0x181532d6e: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec27 = t1138;
    *(uint8_t*)0x7fff001fec26 = t1139;
    *(uint8_t*)0x7fff001fec25 = t1140;
    *(uint8_t*)0x7fff001fec24 = t1141;
    *(uint8_t*)0x7fff001fec23 = t1142;
    *(uint8_t*)0x7fff001fec22 = t1143;
    *(uint8_t*)0x7fff001fec21 = t1144;
    *(uint64_t*)0x7fff001fec20 = v15858;

    // 0x181532d93: mov eax, ecx
    *(bytes<0>*)<sym> = t1145;

    // 0x181532d99: and eax, r13d
    *(bytes<0>*)<sym> = t1146;

    // 0x181532d9c: add eax, eax
    *(bytes<0>*)<sym> = t1147;

    // 0x181532d9e: lea r12d, [rcx + r13]
    *(bytes<0>*)<sym> = t1148;

    // 0x181532da5: sub r12d, eax
    *(bytes<0>*)<sym> = t1149;

    // 0x181532db6: and eax, edx
    *(bytes<0>*)<sym> = t1150;

    // 0x181532dc2: and esi, edi
    *(bytes<0>*)<sym> = t1151;

    // 0x181532dc4: and r12d, edi
    *(bytes<0>*)<sym> = t1152;

    // 0x181532dd5: lea r9d, [r8 + r10]
    *(bytes<0>*)<sym> = t1153;

    // 0x181532dde: cmp edx, esi
    *(bytes<0>*)<sym> = t1154;

    // 0x181532de6: cmp r12d, esi
    *(bytes<0>*)<sym> = t1155;

    // 0x181532dec: add r9d, edi
    *(bytes<0>*)<sym> = t1156;

    // 0x181532df2: sub r9d, eax
    *(bytes<0>*)<sym> = t1157;

    // 0x181532df5: sub r9d, edx
    *(bytes<0>*)<sym> = t1158;

    // 0x181532e10: and r13d, ecx
    *(bytes<0>*)<sym> = t1159;

    // 0x181532e18: and ebx, ecx
    *(bytes<0>*)<sym> = t1160;

    // 0x181532e1a: and r11d, ecx
    *(bytes<0>*)<sym> = t1161;

    // 0x181532e28: cmp r10d, ebx
    *(bytes<0>*)<sym> = t1162;

    // 0x181532e2f: add r8d, edi
    *(bytes<0>*)<sym> = t1163;

    // 0x181532e34: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t1164;

    // 0x181532e3e: and ecx, edi
    *(bytes<0>*)<sym> = t1165;

    // 0x181532e40: or ecx, r14d
    *(bytes<0>*)<sym> = t1166;

    // 0x181532e45: cmp r11d, ebx
    *(bytes<0>*)<sym> = t1167;

    // 0x181532e4c: add eax, edx
    *(bytes<0>*)<sym> = t1168;

    // 0x181532e4e: neg eax
    *(bytes<0>*)<sym> = t1169;

    // 0x181532e52: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t1170;

    // 0x181532e5a: and ebx, edx
    *(bytes<0>*)<sym> = t1171;

    // 0x181532e5c: or ebx, edi
    *(bytes<0>*)<sym> = t1172;

    // 0x181532e5e: add ebx, r13d
    *(bytes<0>*)<sym> = t1173;

    // 0x181532e61: add esi, r9d
    *(bytes<0>*)<sym> = t1174;

    // 0x181532e64: add esi, ecx
    *(bytes<0>*)<sym> = t1175;

    // 0x181532e66: sub esi, ebx
    *(bytes<0>*)<sym> = t1176;

    // 0x181532e8a: mov qword ptr [rbp - 0x1e0], r12
    *(uint8_t*)0x7fff001fec47 = t1177;
    *(uint8_t*)0x7fff001fec46 = t1178;
    *(uint8_t*)0x7fff001fec45 = t1179;
    *(uint8_t*)0x7fff001fec44 = t1180;
    *(uint8_t*)0x7fff001fec43 = t1181;
    *(uint8_t*)0x7fff001fec42 = t1182;
    *(uint8_t*)0x7fff001fec41 = t1183;
    *(uint64_t*)0x7fff001fec40 = v16349;

    // 0x181532ecb: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532ed5: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532f06: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532f0f: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532f19: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533022: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v16919;

    // 0x181533050: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533057: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533087: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153308e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153309a: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815331a4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v17483;

    // 0x1815331d9: mov dword ptr [rbp - 0x120], ecx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x1815331ea: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001feda8 = v17581;

    // 0x1815331f8: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16376;

    // 0x18153320c: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533211: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533222: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v17683;

    // 0x18153323e: mov dword ptr [rbp - 0x60], edi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x181533258: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153326a: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533272: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533288: mov byte ptr [rbp - 0x14], al
    *(uint8_t*)0x7fff001fee0c = 0x0;

    // 0x181533381: mov dword ptr [rbp - 0x2c], edx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint32_t*)0x7fff001fedf4 = 0x1;

    // 0x18153338a: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18153339d: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1815333ab: mov dword ptr [rbp - 0x11c], eax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x1815333b9: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v16385;

    // 0x1815333c0: mov dword ptr [rbp - 0x80], esi
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1815333cf: mov dword ptr [rbp - 0x38], edi
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1815333d8: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815333df: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815333ee: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v18373;

    // 0x18153340a: mov dword ptr [rbp - 0x68], edx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x181533419: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x181533429: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153342e: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153343c: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153354c: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x181533561: cmp r14b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533569: test r14b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533592: cmp r12b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533598: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815335a6: test r12b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153362e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533634: mov byte ptr [rbp - 0x12], bl
    *(uint8_t*)0x7fff001fee0e = 0x1;

    // 0x181533670: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533677: mov byte ptr [rbp - 0x13], r8b
    *(uint8_t*)0x7fff001fee0d = 0x1;

    // 0x1815336b6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815336bc: mov byte ptr [rbp - 0x11], al
    *(uint8_t*)0x7fff001fee0f = 0x1;

    // 0x1815336c1: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x5a;
    *(uint8_t*)0x7fff001fed1a = 0xbf;
    *(uint8_t*)0x7fff001fed19 = 0xfb;
    *(uint64_t*)0x7fff001fed18 = v19386;

    // 0x1815336e2: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1815336f2: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1815336fe: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533707: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533732: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533744: cmp cl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153374e: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815337e7: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v19712;

    // 0x181533865: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v19987;

    // 0x181533890: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533897: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815338c7: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815338d1: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815338dd: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815339e9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v20551;

    // 0x1815339fa: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533a03: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533a2f: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533a36: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533a44: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533acf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533ad5: mov byte ptr [rbp - 0xe], bl
    *(uint8_t*)0x7fff001fee12 = 0x1;

    // 0x181533b11: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533b18: mov byte ptr [rbp - 0xf], r8b
    *(uint8_t*)0x7fff001fee11 = 0x1;

    // 0x181533b58: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533b5e: mov byte ptr [rbp - 0xd], al
    *(uint8_t*)0x7fff001fee13 = 0x1;

    // 0x181533b64: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0xc;
    *(uint8_t*)0x7fff001fecda = 0x9c;
    *(uint8_t*)0x7fff001fecd9 = 0xa9;
    *(uint64_t*)0x7fff001fecd8 = v21084;

    // 0x181533b96: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533b9d: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533bd0: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533bd7: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533be3: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533cef: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v21655;

    // 0x181533d19: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533d22: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533d52: cmp cl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533d5c: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533d6a: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533e76: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22221;

    // 0x181533e90: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xc;
    *(uint8_t*)0x7fff001fed52 = 0x9c;
    *(uint8_t*)0x7fff001fed51 = 0xa9;
    *(uint64_t*)0x7fff001fed50 = v22262;

    // 0x181533ea9: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v22293;

    // 0x181533ebe: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x5a;
    *(uint8_t*)0x7fff001fec7a = 0xbf;
    *(uint8_t*)0x7fff001fec79 = 0xfb;
    *(uint64_t*)0x7fff001fec78 = v22330;

    // 0x181533ef9: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v19478;

    // 0x181533f0d: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533f19: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533f45: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533f55: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533f5b: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181534066: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v22941;

    // 0x18153409b: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815340a2: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815340d1: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815340d8: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815340e6: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815341f3: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v23503;

    // 0x181534218: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v23549;

    // 0x18153423a: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v21677;

    // 0x181534253: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v23634;

    // 0x181534261: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153426c: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153428f: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v23744;

    // 0x1815342a9: cmp r13b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815342af: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815342bd: test dl, 7
    *(bytes<0>*)<sym> = 0x0;
```
