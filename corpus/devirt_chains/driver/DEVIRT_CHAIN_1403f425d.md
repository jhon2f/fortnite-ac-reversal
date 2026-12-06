# Devirtualized pseudocode — chain driver_1403f425d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f425d` |
| seed | `0xc6d379006ba052f1` |
| insns_emulated | `4000` |
| expected_insns | `1020` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ce848` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2085 |
| raw mem_writes | 5842 |
| stmts after lifting | 7927 |
| constant-only writes before fold | 5941 |
| constant-only writes after fold  | 5941 |
| byte-stores coalesced | 244 |
| stmts killed by DCE | 5312 |
| CSE duplicate RHS avoided | 35 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ce84a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3924)
    t2 = zext<?>(v3927)
    t3 = zext<?>(v3935)
    t4 = zext<?>(v3938)
    t5 = (v3946 >> 0x15)
    t6 = zext<?>(v3955)
    t7 = zext<?>(v3958)
    t8 = zext<?>(v3974)
    t9 = (v3975 << 0x15)
   t10 = (v3939 | v3985)
   t11 = zext<?>(v3999)
   t12 = (v4007 >> 0x2a)
   t13 = zext<?>(v4027)
   t14 = zext<?>(v4030)
   t15 = zext<?>(v4046)
   t16 = (v4055 & v3992)
   t17 = zext<?>(v4064)
   t18 = (v4047 << 0x2a)
   t19 = (v4057 | v4072)
   t20 = (v4086 >> 0x3f)
   t21 = concat(extract<63:8>(v3959), (((~(v4097) & ~(v4101)) == 1) ? 0x1 : 0x0))
   t22 = concat(extract<63:8>(v3959), ((((~(v4097) & ~(v4101)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4088)))
   t23 = zext<?>(v4260)
   t24 = (v4261 << 0x3f)
   t25 = ((extract<0:0>((v4079 >> 0x3f)) == 0) ? v4079 : (v4079 & (v4079 - 0x8000000000000000)))
   t26 = (v4271 | v4263)
   t27 = (v4280 - v4273)
   t28 = (v4304 - v4273)
   t29 = (v4328 + v4320)
   t30 = (v5304 ^ v5300)
   t31 = (v5306 * v5300)
   t32 = (v5317 >> 0x3c)
   t33 = (v5326 >> 0x20)
   t34 = (v5328 >> (zext<64>(extract<7:0>(v5319)) & 0x3f))
   t35 = (v5335 ^ v5313)
   t36 = (v5360 * v5300)
   t37 = (v5373 ^ v5371)
   t38 = (v5375 * v5371)
   t39 = (v5386 >> 0x3c)
   t40 = (v5395 >> 0x20)
   t41 = (v5397 >> (zext<64>(extract<7:0>(v5388)) & 0x3f))
   t42 = (v5404 ^ v5382)
   t43 = (v5411 * v5371)
   t44 = (v5418 ^ v5367)
   t45 = (v5467 ^ v5460)
   t46 = concat(0x0, ((v5481 == 0) ? 0x1 : 0x0))
   t47 = (v5498 ^ v5496)
   t48 = (v5500 * v5496)
   t49 = (v5511 >> 0x3c)
   t50 = (v5520 >> 0x20)
   t51 = (v5522 >> (zext<64>(extract<7:0>(v5513)) & 0x3f))
   t52 = (v5529 ^ v5507)
   t53 = (v5536 * v5496)
   t54 = (v5543 ^ v5367)
   t55 = (v5554 ^ v5547)
   t56 = concat(0x0, ((v5568 == 0) ? 0x1 : 0x0))
   t57 = (v5585 ^ v5583)
   t58 = (v5587 * v5583)
   t59 = (v5598 >> 0x3c)
   t60 = (v5607 >> 0x20)
   t61 = (v5609 >> (zext<64>(extract<7:0>(v5600)) & 0x3f))
   t62 = (v5616 ^ v5594)
   t63 = (v5634 * v5583)
   t64 = (v5641 ^ v5367)
   t65 = (v5652 ^ v5645)
   t66 = concat(0x0, ((v5666 == 0) ? 0x1 : 0x0))
   t67 = (v5563 | v5476)
   t68 = (v5670 | v5661)
   t69 = concat(0x0, ((v5689 == 1) ? 0x1 : 0x0))
   t70 = (v5302 ^ v5714)
   t71 = (v5716 * v5714)
   t72 = (v5727 >> 0x3c)
   t73 = (v5736 >> 0x20)
   t74 = (v5740 >> (zext<64>(extract<7:0>(v5729)) & 0x3f))
   t75 = (v5747 ^ v5738)
   t76 = (v5776 * v5714)
   t77 = (v5783 ^ v5367)
   t78 = (v5823 + v5815)
   t79 = (v6395 & v6391)
   t80 = (0x102 + v6393)
   t81 = (v6404 & v6391)
   t82 = (v6413 >> 0x21)
   t83 = zext<?>(v6443)
   t84 = (v6444 << 0x21)
   t85 = (v6463 | v6406)
   t86 = (v6477 * v6470)
   t87 = (v6479 - v6483)
   t88 = (v6510 * v6483)
   t89 = (v5668 | v5483)
   t90 = (v6642 | v6635)
   t91 = (v6644 | v2822)
   t92 = (v6660 * v6662)
   t93 = (v6668 * v6662)
   t94 = (v6679 * v6675)
   t95 = (v6681 + v6664)
   t96 = (v6675 * v6658)
   t97 = (v6697 * v6662)
   t98 = (v6703 * v6662)
   t99 = (v6699 + v6693)
  t100 = (v6705 + v6693)
  t101 = (v6881 * v6883)
  t102 = (v7362 - v7364)
  t103 = (v7388 - v7380)
  t104 = (v7398 + v7390)
  t105 = (v7414 - v7380)
  t106 = (v7712 - v7380)
  t107 = (v7740 + v7738)
  t108 = (v7380 + v4116)
  t109 = (v7774 + v7766)
  t110 = (v9090 + v8539)
  t111 = zext<?>(v10118)
  t112 = zext<?>(v10140)
  t113 = zext<?>(v10145)
  t114 = zext<?>(v10159)
  t115 = concat(extract<63:16>(v10160), (extract<15:0>(v10159) + zext<?>(v10169)))
  t116 = zext<?>(v10183)
  t117 = zext<?>(v10186)
  t118 = zext<?>(v10194)
  t119 = zext<?>(v10415)
  t120 = zext<?>(v10424)
  t121 = zext<?>(v10434)
  t122 = zext<?>(v10443)
  t123 = concat(extract<63:8>(v10402), 0x1)
  t124 = zext<?>(v10501)
  t125 = zext<?>(v10509)
  t126 = concat(0x0, ((v10529 == 0) ? 0x1 : 0x0))
  t127 = zext<?>(v10533)
  t128 = zext<?>(v10542)
  t129 = zext<?>(v10553)
  t130 = zext<?>(v10561)
  t131 = zext<?>(v10570)
  t132 = zext<?>(v10579)
  t133 = concat(extract<63:8>(v10580), (((~(v10589) & ~(v10593)) == 1) ? 0x1 : 0x0))
  t134 = concat(extract<63:8>(v10554), ((v10617 == 0) ? 0x1 : 0x0))
  t135 = concat(0x0, ((v10617 == 1) ? 0x1 : 0x0))
  t136 = concat(0x0, (((v10529 == 0) ? 0x1 : 0x0) & ((v10617 == 1) ? 0x1 : 0x0)))
  t137 = concat(0x0, ((((v10529 == 0) ? 0x1 : 0x0) & ((v10617 == 1) ? 0x1 : 0x0)) | ((v10617 == 0) ? 0x1 : 0x0)))
  t138 = concat(extract<63:8>(v10580), ((((~(v10589) & ~(v10593)) == 1) ? 0x1 : 0x0) - ((((v10529 == 0) ? 0x1 : 0x0) & ((v10617 == 1) ? 0x1 : 0x0)) | ((v10617 == 0) ? 0x1 : 0x0))))
  t139 = (v10543 << 0x1d)
  t140 = (v10444 | v10645)
  t141 = (v10652 & v10659)
  t142 = zext<?>(v10669)
  t143 = (v10670 << 0x3a)
  t144 = (v10661 | v10672)
  t145 = (v10688 ^ v10686)
  t146 = (v10690 * v10686)
  t147 = (v10701 >> 0x3c)
  t148 = (v10710 >> 0x20)
  t149 = (v10712 >> (zext<64>(extract<7:0>(v10703)) & 0x3f))
  t150 = (v10719 ^ v10697)
  t151 = (v10726 * v10686)
  t152 = (v10739 ^ v10737)
  t153 = (v10741 * v10737)
  t154 = (v10752 >> 0x3c)
  t155 = (v10761 >> 0x20)
  t156 = (v10763 >> (zext<64>(extract<7:0>(v10754)) & 0x3f))
  t157 = (v10770 ^ v10748)
  t158 = (v10777 * v10737)
  t159 = (v10784 ^ v10733)
  t160 = (v10795 ^ v10788)
  t161 = (v10806 ^ v10804)
  t162 = (v10808 * v10804)
  t163 = (v10819 >> 0x3c)
  t164 = (v10828 >> 0x20)
  t165 = (v10830 >> (zext<64>(extract<7:0>(v10821)) & 0x3f))
  t166 = (v10837 ^ v10815)
  t167 = (v10844 * v10804)
  t168 = (v10851 ^ v10733)
  t169 = (v10862 ^ v10855)
  t170 = (v10679 ^ v10871)
  t171 = (v10873 * v10871)
  t172 = (v10884 >> 0x3c)
  t173 = (v10893 >> 0x20)
  t174 = (v10895 >> (zext<64>(extract<7:0>(v10886)) & 0x3f))
  t175 = (v10864 | v10797)
  t176 = (v10902 ^ v10880)
  t177 = (v10916 * v10871)
  t178 = (v10923 ^ v10733)
  t179 = (v10934 ^ v10927)
  t180 = concat(extract<63:8>(v10580), (((((~(v10589) & ~(v10593)) == 1) ? 0x1 : 0x0) - ((((v10529 == 0) ? 0x1 : 0x0) & ((v10617 == 1) ? 0x1 : 0x0)) | ((v10617 == 0) ? 0x1 : 0x0))) & 0x20))
  t181 = concat(extract<63:8>(v10580), ((((((~(v10589) & ~(v10593)) == 1) ? 0x1 : 0x0) - ((((v10529 == 0) ? 0x1 : 0x0) & ((v10617 == 1) ? 0x1 : 0x0)) | ((v10617 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5))
  t182 = concat(0x0, ((((((~(v10589) & ~(v10593)) == 1) ? 0x1 : 0x0) - ((((v10529 == 0) ? 0x1 : 0x0) & ((v10617 == 1) ? 0x1 : 0x0)) | ((v10617 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5))
  t183 = (v10936 | v10909)
  t184 = concat(0x0, ~(((((((~(v10589) & ~(v10593)) == 1) ? 0x1 : 0x0) - ((((v10529 == 0) ? 0x1 : 0x0) & ((v10617 == 1) ? 0x1 : 0x0)) | ((v10617 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5)))
  t185 = concat(extract<63:8>(v10994), ((v10992 == 0) ? 0x1 : 0x0))
  t186 = concat(extract<63:8>(v10994), (((v10992 == 0) ? 0x1 : 0x0) & ~(((((((~(v10589) & ~(v10593)) == 1) ? 0x1 : 0x0) - ((((v10529 == 0) ? 0x1 : 0x0) & ((v10617 == 1) ? 0x1 : 0x0)) | ((v10617 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5))))
  t187 = concat(0x0, (((v10992 == 0) ? 0x1 : 0x0) & ~(((((((~(v10589) & ~(v10593)) == 1) ? 0x1 : 0x0) - ((((v10529 == 0) ? 0x1 : 0x0) & ((v10617 == 1) ? 0x1 : 0x0)) | ((v10617 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5))))
  t188 = zext<?>(v11070)
  t189 = (v10373 * v11071)
  t190 = (v11054 + v11084)
  t191 = (v11294 - v11292)
  t192 = (v11304 + v11296)
  t193 = (v11333 ^ v11329)
  t194 = (v11335 * v11329)
  t195 = (v11346 >> 0x3c)
  t196 = (v11355 >> 0x20)
  t197 = (v11357 >> (zext<64>(extract<7:0>(v11348)) & 0x3f))
  t198 = (v11327 + v11292)
  t199 = (v11364 ^ v11342)
  t200 = (v11390 * v11329)
  t201 = (v11403 ^ v11401)
  t202 = (v11405 * v11401)
  t203 = (v11416 >> 0x3c)
  t204 = (v11425 >> 0x20)
  t205 = (v11427 >> (zext<64>(extract<7:0>(v11418)) & 0x3f))
  t206 = (v11434 ^ v11412)
  t207 = (v11452 ^ v11450)
  t208 = (v11454 * v11450)
  t209 = (v11465 >> 0x3c)
  t210 = (v11474 >> 0x20)
  t211 = (v11476 >> (zext<64>(extract<7:0>(v11467)) & 0x3f))
  t212 = (v11448 * v11401)
  t213 = (v11483 ^ v11461)
  t214 = (v11494 * v11450)
  t215 = (v11501 ^ v11397)
  t216 = (v11514 ^ v11512)
  t217 = (v11516 * v11512)
  t218 = (v11527 >> 0x3c)
  t219 = (v11536 >> 0x20)
  t220 = (v11538 >> (zext<64>(extract<7:0>(v11529)) & 0x3f))
  t221 = (v11552 ^ v11505)
  t222 = (v11545 ^ v11523)
  t223 = (v11561 * v11512)
  t224 = (v11568 ^ v11397)
  t225 = (v11579 ^ v11572)
  t226 = (v11612 ^ v11397)
  t227 = (v11632 + v11614)
  t228 = (v11581 | v11554)
  t229 = concat(0x0, ((v11654 == 1) ? 0x1 : 0x0))
  t230 = (v11660 ^ v11658)
  t231 = (v11662 * v11658)
  t232 = (v11673 >> 0x3c)
  t233 = (v11682 >> 0x20)
  t234 = (v11684 >> (zext<64>(extract<7:0>(v11675)) & 0x3f))
  t235 = (v11691 ^ v11669)
  t236 = (v11698 * v11658)
  t237 = (v11705 ^ v11397)
  t238 = concat(0x0, ((v11731 == 1) ? 0x1 : 0x0))
  t239 = (v11739 ^ v11737)
  t240 = (v11741 * v11737)
  t241 = (v11752 >> 0x3c)
  t242 = (v11761 >> 0x20)
  t243 = (v11763 >> (zext<64>(extract<7:0>(v11754)) & 0x3f))
  t244 = zext<?>(v11777)
  t245 = (v11770 ^ v11748)
  t246 = (v11796 * v11737)
  t247 = (v11809 ^ v11807)
  t248 = (v11811 * v11807)
  t249 = (v11822 >> 0x3c)
  t250 = (v11831 >> 0x20)
  t251 = (v11833 >> (zext<64>(extract<7:0>(v11824)) & 0x3f))
  t252 = (v11840 ^ v11818)
  t253 = (v11847 * v11807)
  t254 = (v11634 * v11778)
  t255 = (v11882 - v11858)
  t256 = (v11854 ^ v11803)
  t257 = (v11903 ^ v11896)
  t258 = concat(0x0, ((v11917 == 0) ? 0x1 : 0x0))
  t259 = (v11934 ^ v11932)
  t260 = (v11936 * v11932)
  t261 = (v11947 >> 0x3c)
  t262 = (v11956 >> 0x20)
  t263 = (v11958 >> (zext<64>(extract<7:0>(v11949)) & 0x3f))
  t264 = (v11965 ^ v11943)
  t265 = (v11972 * v11932)
  t266 = (v11979 ^ v11803)
  t267 = (v11990 ^ v11983)
  t268 = concat(0x0, ((v12004 == 0) ? 0x1 : 0x0))
  t269 = (v12021 ^ v12019)
  t270 = (v12023 * v12019)
  t271 = (v12034 >> 0x3c)
  t272 = (v12043 >> 0x20)
  t273 = (v12045 >> (zext<64>(extract<7:0>(v12036)) & 0x3f))
  t274 = (v12052 ^ v12030)
  t275 = (v12059 * v12019)
  t276 = (v12066 ^ v11803)
  t277 = (v12077 ^ v12070)
  t278 = concat(0x0, ((v12091 == 0) ? 0x1 : 0x0))
  t279 = (v11999 | v11912)
  t280 = (v12106 | v12086)
  t281 = concat(0x0, ((v12125 == 1) ? 0x1 : 0x0))
  t282 = (v12137 ^ v12135)
  t283 = (v12139 * v12135)
  t284 = (v12150 >> 0x3c)
  t285 = (v12159 >> 0x20)
  t286 = (v12161 >> (zext<64>(extract<7:0>(v12152)) & 0x3f))
  t287 = (v12168 ^ v12146)
  t288 = (v12208 * v12135)
  t289 = (v12215 ^ v11803)
  t290 = (v12245 - v12237)
  t291 = (v12255 + v12247)
  t292 = (v12281 ^ v12277)
  t293 = (v12283 * v12277)
  t294 = (v12294 >> 0x3c)
  t295 = (v12303 >> 0x20)
  t296 = (v12305 >> (zext<64>(extract<7:0>(v12296)) & 0x3f))
  t297 = (v12321 ^ v12319)
  t298 = (v12323 * v12319)
  t299 = (v12334 >> 0x3c)
  t300 = (v12343 >> 0x20)
  t301 = (v12345 >> (zext<64>(extract<7:0>(v12336)) & 0x3f))
  t302 = (v12312 ^ v12290)
  t303 = (v12359 * v12277)
  t304 = (v12352 ^ v12330)
  t305 = (v12370 * v12319)
  t306 = (v12366 ^ v12377)
  t307 = (v12388 ^ v12381)
  t308 = (v12399 ^ v12397)
  t309 = (v12401 * v12397)
  t310 = (v12412 >> 0x3c)
  t311 = (v12421 >> 0x20)
  t312 = (v12423 >> (zext<64>(extract<7:0>(v12414)) & 0x3f))
  t313 = (v12430 ^ v12408)
  t314 = (v12437 * v12397)
  t315 = (v12444 ^ v12377)
  t316 = (v12455 ^ v12448)
  t317 = (v12466 ^ v12464)
  t318 = (v12468 * v12464)
  t319 = (v12479 >> 0x3c)
  t320 = (v12488 >> 0x20)
  t321 = (v12490 >> (zext<64>(extract<7:0>(v12481)) & 0x3f))
  t322 = (v12457 | v12390)
  t323 = (v12497 ^ v12475)
  t324 = (v12511 * v12464)
  t325 = (v12518 ^ v12377)
  t326 = (v12529 ^ v12522)
  t327 = (v12549 - v12269)
  t328 = (v12531 | v12504)
  t329 = concat(0x0, ((v12581 == 1) ? 0x1 : 0x0))
  t330 = (v12609 ^ v12607)
  t331 = (v12611 * v12607)
  t332 = (v12622 >> 0x3c)
  t333 = (v12631 >> 0x20)
  t334 = (v12633 >> (zext<64>(extract<7:0>(v12624)) & 0x3f))
  t335 = (v12640 ^ v12618)
  t336 = (v12647 * v12607)
  t337 = (v12654 ^ v12377)
  t338 = (v12676 - v12269)
  t339 = (v12694 + v12686)
  t340 = (v12731 - v12723)
  t341 = (v12753 - v12745)
  t342 = concat(extract<63:8>(v12763), 0x0)
  t343 = (v12269 + v8928)
  t344 = zext<?>(v12881)
  t345 = zext<?>(v12886)
  t346 = zext<?>(v12896)
  t347 = zext<?>(v12899)
  t348 = zext<?>(v12907)
  t349 = zext<?>(v12916)
  t350 = zext<?>(v12925)
  t351 = zext<?>(v12933)
  t352 = zext<?>(v12942)
  t353 = zext<?>(v12945)
  t354 = zext<?>(v12954)
  t355 = (v12962 >> 0x1a)
  t356 = zext<?>(v12971)
  t357 = zext<?>(v12974)
  t358 = (v12982 >> 0x19)
  t359 = zext<?>(v12991)
  t360 = concat(0x0, (((~(v13008) & ~(v13012)) == 1) ? 0x1 : 0x0))
  t361 = zext<?>(v13024)
  t362 = zext<?>(v13035)
  t363 = zext<?>(v13044)
  t364 = (v13045 << 0x1a)
  t365 = (v12955 | v13055)
  t366 = zext<?>(v13069)
  t367 = zext<?>(v13077)
  t368 = (v13085 >> 0x34)
  t369 = (v12279 >> 0x33)
  t370 = zext<?>(v13101)
  t371 = concat(0x0, (((~(v13118) & ~(v13122)) == 1) ? 0x1 : 0x0))
  t372 = zext<?>(v13133)
  t373 = concat(0x0, ((v13139 == 1) ? 0x1 : 0x0))
  t374 = zext<?>(v13143)
  t375 = zext<?>(v13151)
  t376 = zext<?>(v13159)
  t377 = concat(extract<63:16>(v13087), (extract<15:0>(v13087) + zext<?>(v13169)))
  t378 = zext<?>(v13194)
  t379 = (v13062 & v13203)
  t380 = zext<?>(v13212)
  t381 = (v13213 << 0x34)
  t382 = (v13205 | v13221)
  t383 = (v13235 * v13228)
  t384 = (v13469 + v12821)
  t385 = (v13471 + 0x70b90)
  t386 = (v13609 | v13611)
  t387 = (v13622 | v13613)
  t388 = concat(0x0, (((v11917 == 0) ? 0x1 : 0x0) | ((v12091 == 0) ? 0x1 : 0x0)))
  t389 = (v13624 | v13638)
  t390 = concat(0x0, (((v12004 == 0) ? 0x1 : 0x0) | 0x1))
  t391 = concat(0x0, ((((v12004 == 0) ? 0x1 : 0x0) | 0x1) | (((v11917 == 0) ? 0x1 : 0x0) | ((v12091 == 0) ? 0x1 : 0x0))))
  t392 = concat(0x0, (((((v12004 == 0) ? 0x1 : 0x0) | 0x1) | (((v11917 == 0) ? 0x1 : 0x0) | ((v12091 == 0) ? 0x1 : 0x0))) & 0x91))
  t393 = (v13677 - v11614)
  t394 = (v13687 + v13679)
  t395 = zext<?>(v13714)
  t396 = (v13744 * v11778)
  t397 = (v13750 + v13746)
  t398 = (v13764 + v13772)
  t399 = (v13706 * v13946)
  t400 = (v13960 * v13954)
  t401 = (v13962 + v13950)
  t402 = (v13978 * v13954)
  t403 = (v13980 + v13974)
  t404 = (v13992 * v13994)
  t405 = (v13994 * v13944)
  t406 = (v13996 + v13984)
  t407 = (v14000 + v13984)
  t408 = (v14076 * v14067)
  t409 = (v14082 + v14078)
  t410 = (v14084 * v9185)
  t411 = (v14173 * v14175)
  t412 = (v14181 * v14177)
  t413 = (v14187 * v14177)
  t414 = (v14183 + v14171)
  t415 = (v14189 - v14171)
  t416 = (v14336 - v14328)
  t417 = (v14352 - v14328)
  t418 = (v14372 + v14370)
  t419 = (v14404 - v14396)
  t420 = (v14426 - v14418)
  t421 = (v14418 + v8928)
  t422 = (v14444 + v14436)
  t423 = (v14477 * v14175)
  t424 = (v14493 + v14485)
  t425 = (v14515 + v14507)
  t426 = (v14537 + v14529)
  t427 = (v14551 + v14559)
  t428 = (v14479 + v9146)
  t429 = (v14629 + v14621)
  t430 = (v14631 + v13479)
  t431 = extract<63:56>(v2048)
  t432 = extract<55:48>(v2048)
  t433 = extract<47:40>(v2048)
  t434 = extract<39:32>(v2048)
  t435 = extract<31:24>(v2048)
  t436 = extract<23:16>(v2048)
  t437 = extract<15:8>(v2048)
  t438 = extract<63:56>(v2050)
  t439 = extract<55:48>(v2050)
  t440 = extract<47:40>(v2050)
  t441 = extract<39:32>(v2050)
  t442 = extract<31:24>(v2050)
  t443 = extract<23:16>(v2050)
  t444 = extract<15:8>(v2050)
  t445 = extract<63:56>(v2054)
  t446 = extract<55:48>(v2054)
  t447 = extract<47:40>(v2054)
  t448 = extract<39:32>(v2054)
  t449 = extract<31:24>(v2054)
  t450 = extract<23:16>(v2054)
  t451 = extract<15:8>(v2054)
  t452 = extract<63:56>(v2058)
  t453 = extract<55:48>(v2058)
  t454 = extract<47:40>(v2058)
  t455 = extract<39:32>(v2058)
  t456 = extract<31:24>(v2058)
  t457 = extract<23:16>(v2058)
  t458 = extract<15:8>(v2058)
  t459 = extract<63:56>(v2056)
  t460 = extract<55:48>(v2056)
  t461 = extract<47:40>(v2056)
  t462 = extract<39:32>(v2056)
  t463 = extract<31:24>(v2056)
  t464 = extract<23:16>(v2056)
  t465 = extract<15:8>(v2056)
  t466 = extract<63:56>(v2051)
  t467 = extract<55:48>(v2051)
  t468 = extract<47:40>(v2051)
  t469 = extract<39:32>(v2051)
  t470 = extract<31:24>(v2051)
  t471 = extract<23:16>(v2051)
  t472 = extract<15:8>(v2051)
  t473 = extract<63:56>(v2053)
  t474 = extract<55:48>(v2053)
  t475 = extract<47:40>(v2053)
  t476 = extract<39:32>(v2053)
  t477 = extract<31:24>(v2053)
  t478 = extract<23:16>(v2053)
  t479 = extract<15:8>(v2053)
  t480 = extract<63:56>(v2055)
  t481 = extract<55:48>(v2055)
  t482 = extract<47:40>(v2055)
  t483 = extract<39:32>(v2055)
  t484 = extract<31:24>(v2055)
  t485 = extract<23:16>(v2055)
  t486 = extract<15:8>(v2055)
  t487 = extract<63:56>(v2057)
  t488 = extract<55:48>(v2057)
  t489 = extract<47:40>(v2057)
  t490 = extract<39:32>(v2057)
  t491 = extract<31:24>(v2057)
  t492 = extract<23:16>(v2057)
  t493 = extract<15:8>(v2057)
  t494 = extract<63:56>(v2403)
  t495 = extract<55:48>(v2403)
  t496 = extract<47:40>(v2403)
  t497 = extract<39:32>(v2403)
  t498 = extract<31:24>(v2403)
  t499 = extract<23:16>(v2403)
  t500 = extract<15:8>(v2403)
  t501 = extract<63:56>(v2059)
  t502 = extract<55:48>(v2059)
  t503 = extract<47:40>(v2059)
  t504 = extract<39:32>(v2059)
  t505 = extract<31:24>(v2059)
  t506 = extract<23:16>(v2059)
  t507 = extract<15:8>(v2059)
  t508 = extract<63:56>(v2049)
  t509 = extract<55:48>(v2049)
  t510 = extract<47:40>(v2049)
  t511 = extract<39:32>(v2049)
  t512 = extract<31:24>(v2049)
  t513 = extract<23:16>(v2049)
  t514 = extract<15:8>(v2049)
  t515 = extract<63:56>(v3905)
  t516 = extract<55:48>(v3905)
  t517 = extract<47:40>(v3905)
  t518 = extract<39:32>(v3905)
  t519 = extract<31:24>(v3905)
  t520 = extract<23:16>(v3905)
  t521 = extract<15:8>(v3905)
  t522 = extract<31:0>(v3920)
  t523 = (v3924 & 0x1fffff)
  t524 = extract<31:0>((0x20a + v3920))
  t525 = (v3935 & 0x1fffff)
  t526 = extract<31:0>(v3948)
  t527 = (v3955 & 0x1fffff)
  t528 = (v3938 - v3927)
  t529 = (extract<31:0>(v3948) + zext<?>(v3968))
  t530 = (v3974 & 0x1fffff)
  t531 = extract<63:56>(v3920)
  t532 = extract<55:48>(v3920)
  t533 = extract<47:40>(v3920)
  t534 = extract<39:32>(v3920)
  t535 = extract<31:24>(v3920)
  t536 = extract<23:16>(v3920)
  t537 = extract<15:8>(v3920)
  t538 = extract<31:0>(v4020)
  t539 = (v4027 & 0x1fffff)
  t540 = (v3999 - v3958)
  t541 = (extract<31:0>(v4020) + zext<?>(v4040))
  t542 = (0x1fffff & v4046)
  t543 = (v4030 - v4064)
  t544 = extract<63:56>(v4129)
  t545 = extract<55:48>(v4129)
  t546 = extract<47:40>(v4129)
  t547 = extract<39:32>(v4129)
  t548 = extract<31:24>(v4129)
  t549 = extract<23:16>(v4129)
  t550 = extract<15:8>(v4129)
  t551 = extract<63:56>(v4142)
  t552 = extract<55:48>(v4142)
  t553 = extract<47:40>(v4142)
  t554 = extract<39:32>(v4142)
  t555 = extract<31:24>(v4142)
  t556 = extract<23:16>(v4142)
  t557 = extract<15:8>(v4142)
  t558 = extract<63:56>(v4157)
  t559 = extract<55:48>(v4157)
  t560 = extract<47:40>(v4157)
  t561 = extract<39:32>(v4157)
  t562 = extract<31:24>(v4157)
  t563 = extract<23:16>(v4157)
  t564 = extract<15:8>(v4157)
  t565 = extract<63:56>(v4183)
  t566 = extract<55:48>(v4183)
  t567 = extract<47:40>(v4183)
  t568 = extract<39:32>(v4183)
  t569 = extract<31:24>(v4183)
  t570 = extract<23:16>(v4183)
  t571 = extract<15:8>(v4183)
  t572 = extract<63:56>(v4196)
  t573 = extract<55:48>(v4196)
  t574 = extract<47:40>(v4196)
  t575 = extract<39:32>(v4196)
  t576 = extract<31:24>(v4196)
  t577 = extract<23:16>(v4196)
  t578 = extract<15:8>(v4196)
  t579 = extract<63:56>(v4209)
  t580 = extract<55:48>(v4209)
  t581 = extract<47:40>(v4209)
  t582 = extract<39:32>(v4209)
  t583 = extract<31:24>(v4209)
  t584 = extract<23:16>(v4209)
  t585 = extract<15:8>(v4209)
  t586 = extract<63:56>(v4235)
  t587 = extract<55:48>(v4235)
  t588 = extract<47:40>(v4235)
  t589 = extract<39:32>(v4235)
  t590 = extract<31:24>(v4235)
  t591 = extract<23:16>(v4235)
  t592 = extract<15:8>(v4235)
  t593 = ((((~(v4097) & ~(v4101)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4088))
  t594 = zext<?>(v4259)
  t595 = extract<63:56>(v4356)
  t596 = extract<55:48>(v4356)
  t597 = extract<47:40>(v4356)
  t598 = extract<39:32>(v4356)
  t599 = extract<31:24>(v4356)
  t600 = extract<23:16>(v4356)
  t601 = extract<15:8>(v4356)
  t602 = extract<63:56>(v5787)
  t603 = extract<55:48>(v5787)
  t604 = extract<47:40>(v5787)
  t605 = extract<39:32>(v5787)
  t606 = extract<31:24>(v5787)
  t607 = extract<23:16>(v5787)
  t608 = extract<15:8>(v5787)
  t609 = (v6406 - v6397)
  t610 = (extract<31:0>(v6415) + zext<?>(v6424))
  t611 = extract<63:56>(v6538)
  t612 = extract<55:48>(v6538)
  t613 = extract<47:40>(v6538)
  t614 = extract<39:32>(v6538)
  t615 = extract<31:24>(v6538)
  t616 = extract<23:16>(v6538)
  t617 = extract<15:8>(v6538)
  t618 = extract<63:56>(v6749)
  t619 = extract<55:48>(v6749)
  t620 = extract<47:40>(v6749)
  t621 = extract<39:32>(v6749)
  t622 = extract<31:24>(v6749)
  t623 = extract<23:16>(v6749)
  t624 = extract<15:8>(v6749)
  t625 = extract<63:56>(v6843)
  t626 = extract<55:48>(v6843)
  t627 = extract<47:40>(v6843)
  t628 = extract<39:32>(v6843)
  t629 = extract<31:24>(v6843)
  t630 = extract<23:16>(v6843)
  t631 = extract<15:8>(v6843)
  t632 = extract<63:56>(v6862)
  t633 = extract<55:48>(v6862)
  t634 = extract<47:40>(v6862)
  t635 = extract<39:32>(v6862)
  t636 = extract<31:24>(v6862)
  t637 = extract<23:16>(v6862)
  t638 = extract<15:8>(v6862)
  t639 = extract<63:56>(v7206)
  t640 = extract<55:48>(v7206)
  t641 = extract<47:40>(v7206)
  t642 = extract<39:32>(v7206)
  t643 = extract<31:24>(v7206)
  t644 = extract<23:16>(v7206)
  t645 = extract<15:8>(v7206)
  t646 = extract<63:56>(v7597)
  t647 = extract<55:48>(v7597)
  t648 = extract<47:40>(v7597)
  t649 = extract<39:32>(v7597)
  t650 = extract<31:24>(v7597)
  t651 = extract<23:16>(v7597)
  t652 = extract<15:8>(v7597)
  t653 = extract<63:56>(v7610)
  t654 = extract<55:48>(v7610)
  t655 = extract<47:40>(v7610)
  t656 = extract<39:32>(v7610)
  t657 = extract<31:24>(v7610)
  t658 = extract<23:16>(v7610)
  t659 = extract<15:8>(v7610)
  t660 = extract<63:56>(v7788)
  t661 = extract<55:48>(v7788)
  t662 = extract<47:40>(v7788)
  t663 = extract<39:32>(v7788)
  t664 = extract<31:24>(v7788)
  t665 = extract<23:16>(v7788)
  t666 = extract<15:8>(v7788)
  t667 = extract<63:56>(v7971)
  t668 = extract<55:48>(v7971)
  t669 = extract<47:40>(v7971)
  t670 = extract<39:32>(v7971)
  t671 = extract<31:24>(v7971)
  t672 = extract<23:16>(v7971)
  t673 = extract<15:8>(v7971)
  t674 = extract<63:56>(v7947)
  t675 = extract<55:48>(v7947)
  t676 = extract<47:40>(v7947)
  t677 = extract<39:32>(v7947)
  t678 = extract<31:24>(v7947)
  t679 = extract<23:16>(v7947)
  t680 = extract<15:8>(v7947)
  t681 = extract<63:56>(v7969)
  t682 = extract<55:48>(v7969)
  t683 = extract<47:40>(v7969)
  t684 = extract<39:32>(v7969)
  t685 = extract<31:24>(v7969)
  t686 = extract<23:16>(v7969)
  t687 = extract<15:8>(v7969)
  t688 = extract<63:56>(v7955)
  t689 = extract<55:48>(v7955)
  t690 = extract<47:40>(v7955)
  t691 = extract<39:32>(v7955)
  t692 = extract<31:24>(v7955)
  t693 = extract<23:16>(v7955)
  t694 = extract<15:8>(v7955)
  t695 = extract<63:56>(v7987)
  t696 = extract<55:48>(v7987)
  t697 = extract<47:40>(v7987)
  t698 = extract<39:32>(v7987)
  t699 = extract<31:24>(v7987)
  t700 = extract<23:16>(v7987)
  t701 = extract<15:8>(v7987)
  t702 = extract<63:56>(v7977)
  t703 = extract<55:48>(v7977)
  t704 = extract<47:40>(v7977)
  t705 = extract<39:32>(v7977)
  t706 = extract<31:24>(v7977)
  t707 = extract<23:16>(v7977)
  t708 = extract<15:8>(v7977)
  t709 = extract<63:56>(v7985)
  t710 = extract<55:48>(v7985)
  t711 = extract<47:40>(v7985)
  t712 = extract<39:32>(v7985)
  t713 = extract<31:24>(v7985)
  t714 = extract<23:16>(v7985)
  t715 = extract<15:8>(v7985)
  t716 = extract<63:56>(v7941)
  t717 = extract<55:48>(v7941)
  t718 = extract<47:40>(v7941)
  t719 = extract<39:32>(v7941)
  t720 = extract<31:24>(v7941)
  t721 = extract<23:16>(v7941)
  t722 = extract<15:8>(v7941)
  t723 = extract<63:56>(v8188)
  t724 = extract<55:48>(v8188)
  t725 = extract<47:40>(v8188)
  t726 = extract<39:32>(v8188)
  t727 = extract<31:24>(v8188)
  t728 = extract<23:16>(v8188)
  t729 = extract<15:8>(v8188)
  t730 = extract<63:56>(v8179)
  t731 = extract<55:48>(v8179)
  t732 = extract<47:40>(v8179)
  t733 = extract<39:32>(v8179)
  t734 = extract<31:24>(v8179)
  t735 = extract<23:16>(v8179)
  t736 = extract<15:8>(v8179)
  t737 = extract<63:56>(v8170)
  t738 = extract<55:48>(v8170)
  t739 = extract<47:40>(v8170)
  t740 = extract<39:32>(v8170)
  t741 = extract<31:24>(v8170)
  t742 = extract<23:16>(v8170)
  t743 = extract<15:8>(v8170)
  t744 = extract<63:56>(v8185)
  t745 = extract<55:48>(v8185)
  t746 = extract<47:40>(v8185)
  t747 = extract<39:32>(v8185)
  t748 = extract<31:24>(v8185)
  t749 = extract<23:16>(v8185)
  t750 = extract<15:8>(v8185)
  t751 = extract<63:56>(v8191)
  t752 = extract<55:48>(v8191)
  t753 = extract<47:40>(v8191)
  t754 = extract<39:32>(v8191)
  t755 = extract<31:24>(v8191)
  t756 = extract<23:16>(v8191)
  t757 = extract<15:8>(v8191)
  t758 = extract<63:56>(v8173)
  t759 = extract<55:48>(v8173)
  t760 = extract<47:40>(v8173)
  t761 = extract<39:32>(v8173)
  t762 = extract<31:24>(v8173)
  t763 = extract<23:16>(v8173)
  t764 = extract<15:8>(v8173)
  t765 = extract<63:56>(v8539)
  t766 = extract<55:48>(v8539)
  t767 = extract<47:40>(v8539)
  t768 = extract<39:32>(v8539)
  t769 = extract<31:24>(v8539)
  t770 = extract<23:16>(v8539)
  t771 = extract<15:8>(v8539)
  t772 = extract<63:56>(v8176)
  t773 = extract<55:48>(v8176)
  t774 = extract<47:40>(v8176)
  t775 = extract<39:32>(v8176)
  t776 = extract<31:24>(v8176)
  t777 = extract<23:16>(v8176)
  t778 = extract<15:8>(v8176)
  t779 = extract<63:56>(v8954)
  t780 = extract<55:48>(v8954)
  t781 = extract<47:40>(v8954)
  t782 = extract<39:32>(v8954)
  t783 = extract<31:24>(v8954)
  t784 = extract<23:16>(v8954)
  t785 = extract<15:8>(v8954)
  t786 = extract<63:56>(v8980)
  t787 = extract<55:48>(v8980)
  t788 = extract<47:40>(v8980)
  t789 = extract<39:32>(v8980)
  t790 = extract<31:24>(v8980)
  t791 = extract<23:16>(v8980)
  t792 = extract<15:8>(v8980)
  t793 = extract<63:56>(v9110)
  t794 = extract<55:48>(v9110)
  t795 = extract<47:40>(v9110)
  t796 = extract<39:32>(v9110)
  t797 = extract<31:24>(v9110)
  t798 = extract<23:16>(v9110)
  t799 = extract<15:8>(v9110)
  t800 = extract<63:56>(v9133)
  t801 = extract<55:48>(v9133)
  t802 = extract<47:40>(v9133)
  t803 = extract<39:32>(v9133)
  t804 = extract<31:24>(v9133)
  t805 = extract<23:16>(v9133)
  t806 = extract<15:8>(v9133)
  t807 = extract<63:56>(v9185)
  t808 = extract<55:48>(v9185)
  t809 = extract<47:40>(v9185)
  t810 = extract<39:32>(v9185)
  t811 = extract<31:24>(v9185)
  t812 = extract<23:16>(v9185)
  t813 = extract<15:8>(v9185)
  t814 = extract<63:56>(v9211)
  t815 = extract<55:48>(v9211)
  t816 = extract<47:40>(v9211)
  t817 = extract<39:32>(v9211)
  t818 = extract<31:24>(v9211)
  t819 = extract<23:16>(v9211)
  t820 = extract<15:8>(v9211)
  t821 = concat(v1079, v1077, v1075, v1073)
  t822 = extract<63:56>(v10119)
  t823 = extract<55:48>(v10119)
  t824 = extract<47:40>(v10119)
  t825 = extract<39:32>(v10119)
  t826 = extract<31:0>((0x1 + v10119))
  t827 = (v10140 & 0xfffff)
  t828 = (v10118 >> 0x14)
  t829 = (v10145 - 0x1)
  t830 = extract<31:0>(v10175)
  t831 = (v10183 << 0x14)
  t832 = (v10186 | v10145)
  t833 = extract<63:56>(v10195)
  t834 = extract<55:48>(v10195)
  t835 = extract<47:40>(v10195)
  t836 = extract<39:32>(v10195)
  t837 = extract<31:24>(v10194)
  t838 = extract<23:16>(v10194)
  t839 = extract<15:8>(v10194)
  t840 = -(v10194)
  t841 = (v10415 & 0x1fffffff)
  t842 = (v10434 & 0x1fffffff)
  t843 = (extract<31:0>(v10175) >> 0x9)
  t844 = (v10501 & 0x7)
  t845 = -(v10509)
  t846 = (v10533 - extract<31:0>(v10531))
  t847 = (v10542 & 0x1fffffff)
  t848 = (v10509 + extract<31:0>(v10531))
  t849 = -(v10561)
  t850 = (0x1fffffff & v10570)
  t851 = (v10579 - v10553)
  t852 = ((((~(v10589) & ~(v10593)) == 1) ? 0x1 : 0x0) - ((((v10529 == 0) ? 0x1 : 0x0) & ((v10617 == 1) ? 0x1 : 0x0)) | ((v10617 == 0) ? 0x1 : 0x0)))
  t853 = zext<?>(v10668)
  t854 = (((v10992 == 0) ? 0x1 : 0x0) & ~(((((((~(v10589) & ~(v10593)) == 1) ? 0x1 : 0x0) - ((((v10529 == 0) ? 0x1 : 0x0) & ((v10617 == 1) ? 0x1 : 0x0)) | ((v10617 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5)))
  t855 = zext<?>(v11069)
  t856 = extract<63:56>(v11071)
  t857 = extract<55:48>(v11071)
  t858 = extract<47:40>(v11071)
  t859 = extract<39:32>(v11071)
  t860 = extract<31:24>(v11070)
  t861 = extract<23:16>(v11070)
  t862 = extract<15:8>(v11070)
  t863 = extract<63:56>(v11371)
  t864 = extract<55:48>(v11371)
  t865 = extract<47:40>(v11371)
  t866 = extract<39:32>(v11371)
  t867 = extract<31:24>(v11371)
  t868 = extract<23:16>(v11371)
  t869 = extract<15:8>(v11371)
  t870 = extract<63:56>(v11614)
  t871 = extract<55:48>(v11614)
  t872 = extract<47:40>(v11614)
  t873 = extract<39:32>(v11614)
  t874 = extract<31:24>(v11614)
  t875 = extract<23:16>(v11614)
  t876 = extract<15:8>(v11614)
  t877 = (v11709 - v11716)
  t878 = (extract<31:0>(v11735) & extract<31:0>(v11656))
  t879 = extract<63:56>(v11778)
  t880 = extract<55:48>(v11778)
  t881 = extract<47:40>(v11778)
  t882 = extract<39:32>(v11778)
  t883 = extract<31:24>(v11777)
  t884 = extract<23:16>(v11777)
  t885 = extract<15:8>(v11777)
  t886 = extract<63:56>(v12219)
  t887 = extract<55:48>(v12219)
  t888 = extract<47:40>(v12219)
  t889 = extract<39:32>(v12219)
  t890 = extract<31:24>(v12219)
  t891 = extract<23:16>(v12219)
  t892 = extract<15:8>(v12219)
  t893 = extract<63:56>(v12658)
  t894 = extract<55:48>(v12658)
  t895 = extract<47:40>(v12658)
  t896 = extract<39:32>(v12658)
  t897 = extract<31:24>(v12658)
  t898 = extract<23:16>(v12658)
  t899 = extract<15:8>(v12658)
  t900 = extract<31:0>(v12279)
  t901 = (v12881 & 0x3ffffff)
  t902 = (v12896 & 0x38e596)
  t903 = (v12899 + v12899)
  t904 = (0x38e596 + extract<31:0>(v12279))
  t905 = (v12916 & 0x3ffffff)
  t906 = -(v12907)
  t907 = extract<31:0>((v12279 + v12934))
  t908 = (v12942 + 0x38e596)
  t909 = (v12945 & 0x3ffffff)
  t910 = extract<31:0>(v12964)
  t911 = (v12971 & 0x3ffffff)
  t912 = (extract<31:0>(v12984) & 0x710dce)
  t913 = (v12954 - v12925)
  t914 = (v12925 - v12886)
  t915 = ((extract<31:0>(v12964) + 0x3886e7) + zext<?>(v13018))
  t916 = (v13024 - v12991)
  t917 = (v13035 - extract<31:0>(v13014))
  t918 = (v13044 & 0x3ffffff)
  t919 = (v13024 & 0x3ffffff)
  t920 = (extract<31:0>(v13094) & 0x850)
  t921 = (v13069 - v13077)
  t922 = (v12991 | extract<31:0>(v13014))
  t923 = (extract<31:0>(v13141) & extract<31:0>(v13014))
  t924 = (v13143 | extract<31:0>(v13124))
  t925 = (v13151 | v13101)
  t926 = (v13077 - v12974)
  t927 = (extract<31:0>(v13175) - v13159)
  t928 = (v13194 + 0xc28)
  t929 = extract<63:56>(v13479)
  t930 = extract<55:48>(v13479)
  t931 = extract<47:40>(v13479)
  t932 = extract<39:32>(v13479)
  t933 = extract<31:24>(v13479)
  t934 = extract<23:16>(v13479)
  t935 = extract<15:8>(v13479)
  t936 = extract<63:56>(v13592)
  t937 = extract<55:48>(v13592)
  t938 = extract<47:40>(v13592)
  t939 = extract<39:32>(v13592)
  t940 = extract<31:24>(v13592)
  t941 = extract<23:16>(v13592)
  t942 = extract<15:8>(v13592)
  t943 = (((((v12004 == 0) ? 0x1 : 0x0) | 0x1) | (((v11917 == 0) ? 0x1 : 0x0) | ((v12091 == 0) ? 0x1 : 0x0))) & 0x91)
  t944 = zext<?>(v13713)
  t945 = extract<63:56>(v14046)
  t946 = extract<55:48>(v14046)
  t947 = extract<47:40>(v14046)
  t948 = extract<39:32>(v14046)
  t949 = extract<31:24>(v14046)
  t950 = extract<23:16>(v14046)
  t951 = extract<15:8>(v14046)
  t952 = extract<63:56>(v14092)
  t953 = extract<55:48>(v14092)
  t954 = extract<47:40>(v14092)
  t955 = extract<39:32>(v14092)
  t956 = extract<31:24>(v14092)
  t957 = extract<23:16>(v14092)
  t958 = extract<15:8>(v14092)
  t959 = extract<63:56>(v14156)
  t960 = extract<55:48>(v14156)
  t961 = extract<47:40>(v14156)
  t962 = extract<39:32>(v14156)
  t963 = extract<31:24>(v14156)
  t964 = extract<23:16>(v14156)
  t965 = extract<15:8>(v14156)
  t966 = extract<63:56>(v14309)
  t967 = extract<55:48>(v14309)
  t968 = extract<47:40>(v14309)
  t969 = extract<39:32>(v14309)
  t970 = extract<31:24>(v14309)
  t971 = extract<23:16>(v14309)
  t972 = extract<15:8>(v14309)
  t973 = extract<63:56>(v14458)
  t974 = extract<55:48>(v14458)
  t975 = extract<47:40>(v14458)
  t976 = extract<39:32>(v14458)
  t977 = extract<31:24>(v14458)
  t978 = extract<23:16>(v14458)
  t979 = extract<15:8>(v14458)
  t980 = extract<63:56>(v14695)
  t981 = extract<55:48>(v14695)
  t982 = extract<47:40>(v14695)
  t983 = extract<39:32>(v14695)
  t984 = extract<31:24>(v14695)
  t985 = extract<23:16>(v14695)
  t986 = extract<15:8>(v14695)
  t987 = extract<63:56>(v14727)
  t988 = extract<55:48>(v14727)
  t989 = extract<47:40>(v14727)
  t990 = extract<39:32>(v14727)
  t991 = extract<31:24>(v14727)
  t992 = extract<23:16>(v14727)
  t993 = extract<15:8>(v14727)
  t994 = extract<63:56>(v14725)
  t995 = extract<55:48>(v14725)
  t996 = extract<47:40>(v14725)
  t997 = extract<39:32>(v14725)
  t998 = extract<31:24>(v14725)
  t999 = extract<23:16>(v14725)
  t1000 = extract<15:8>(v14725)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14136a2b3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c66f83: mov rbp, rsp
    rbp = v2770;

    // 0x140c66f8d: mov r14, r12
    r14 = v2673;

    // 0x140c66f90: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140c66fd0: mov r8, rdx
    r8 = v2852;

    // 0x140c66fd7: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140c67001: mov rdi, rcx
    rdi = v2911;

    // 0x140c67031: mov rax, r8
    rax = v2967;

    // 0x140c6704c: sub r8, rdi
    r8 = v3002;

    // 0x140c6708e: sub rcx, rdi
    rcx = v2911;

    // 0x140c67094: add r15, rdi
    r15 = v3100;

    // 0x140c67097: sub rcx, r9
    rcx = v3092;

    // 0x140c6709a: add r15, r9
    r15 = v3108;

    // 0x140c670a1: add r15, rcx
    r15 = v3124;

    // 0x140c670a4: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140c670b6: mov r8, rcx
    r8 = v3144;

    // 0x140c670b9: mov r10, rcx
    r10 = v3144;

    // 0x140c670bc: xor r8, rdi
    r8 = v3146;

    // 0x140c670c3: mov rcx, r8
    rcx = v3159;

    // 0x140c670ca: mov r9, r8
    r9 = v3159;

    // 0x140c670d7: mov rbx, r9
    rbx = v3188;

    // 0x140c670e4: mov r9, r10
    r9 = v3150;

    // 0x140c670e7: mov r11, r10
    r11 = v3150;

    // 0x140c670ea: xor r9, r8
    r9 = v3197;

    // 0x140c670f1: mov rcx, r9
    rcx = v3210;

    // 0x140c670f8: mov r10, r9
    r10 = v3210;

    // 0x140c67134: mov r9, r11
    r9 = v3201;

    // 0x140c6713e: xor r9, r8
    r9 = v3290;

    // 0x140c67145: mov rcx, r9
    rcx = v3312;

    // 0x140c6714c: mov r10, r9
    r10 = v3312;

    // 0x140c67189: mov r10, r11
    r10 = v3201;

    // 0x140c6718c: xor r10, r9
    r10 = v3399;

    // 0x140c67193: mov rcx, r10
    rcx = v3410;

    // 0x140c6719a: mov r11, r10
    r11 = v3410;

    // 0x140c671f1: mov r11, rdx
    r11 = v3503;

    // 0x140c671f4: xor r11, r10
    r11 = v3507;

    // 0x140c671fb: mov rcx, r11
    rcx = v3518;

    // 0x140c67202: mov rsi, r11
    rsi = v3518;

    // 0x140c67216: mov r12, rdx
    r12 = v3503;

    // 0x140c67219: xor r12, rbx
    r12 = v3547;

    // 0x140c67220: mov rcx, r12
    rcx = v3558;

    // 0x140c67227: mov r13, r12
    r13 = v3558;

    // 0x140c67260: mov rbx, rdx
    rbx = v3503;

    // 0x140c67263: xor rbx, r11
    rbx = v3625;

    // 0x140c6726a: mov rcx, rbx
    rcx = v3647;

    // 0x140c67271: mov r12, rbx
    r12 = v3647;

    // 0x140c67299: mov rax, qword ptr [rbp - 0x68]
    rax = v3079;

    // 0x140c672b8: xor rdx, r10
    rdx = v3740;

    // 0x140c672bf: mov rcx, rdx
    rcx = v3749;

    // 0x140c672c6: mov r12, rdx
    r12 = v3749;

    // 0x140c672d9: mov r11, rax
    r11 = v3714;

    // 0x140c67313: or r9, rcx
    r9 = v3484;

    // 0x140c67319: or r9, rdi
    r9 = v3868;

    // 0x140c6731c: or r9, r10
    r9 = v3875;

    // 0x140c67329: imul rcx, r9
    rcx = v3889;

    // 0x140c6733a: imul rsi, qword ptr [r14 + 0x158]
    rsi = v2059;

    // 0x140c67349: mov rax, qword ptr [r14 + 0x150]
    rax = v2403;

    // 0x140c67355: mov ecx, eax
    rcx = t1;

    // 0x140c67357: and ecx, esi
    rcx = t2;

    // 0x140c67359: lea edi, [rax + 0x20a]
    rdi = t3;

    // 0x140c6735f: and edi, esi
    rdi = t4;

    // 0x140c67361: mov r8, rax
    r8 = v3920;

    // 0x140c67364: shr r8, 0x15
    r8 = t5;

    // 0x140c67368: mov ebx, r8d
    rbx = t6;

    // 0x140c6736b: and ebx, esi
    rbx = t7;

    // 0x140c6736f: adc r8d, 0
    r8 = t8;

    // 0x140c67373: mov ecx, r8d
    rcx = t8;

    // 0x140c67376: shl r8, 0x15
    r8 = t9;

    // 0x140c6737a: or rdi, r8
    rdi = t10;

    // 0x140c6737d: and ecx, esi
    rcx = t11;

    // 0x140c6737f: mov r8, rax
    r8 = v3920;

    // 0x140c67386: shr r8, 0x2a
    r8 = t12;

    // 0x140c6738a: mov r9d, r8d
    r9 = t13;

    // 0x140c6738d: and r9d, esi
    r9 = t14;

    // 0x140c67392: adc r8d, 0
    r8 = t15;

    // 0x140c673a0: and rcx, rdi
    rcx = t16;

    // 0x140c673a3: and esi, r8d
    rsi = t17;

    // 0x140c673a6: shl r8, 0x2a
    r8 = t18;

    // 0x140c673aa: or rcx, r8
    rcx = t19;

    // 0x140c673ad: mov rdi, rax
    rdi = v3920;

    // 0x140c673b0: shr rdi, 0x3f
    rdi = t20;

    // 0x140c673b7: seta bl
    rbx = t21;

    // 0x140c673c1: mov rsi, qword ptr [r14]
    rsi = v2710;

    // 0x140c673cb: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x140c673d6: mov rax, qword ptr [r14 + 0x30]
    rax = v2050;

    // 0x140c673e5: mov rax, qword ptr [r14 + 0x88]
    rax = v2058;

    // 0x140c673f0: mov r10, qword ptr [r14 + 0xc0]
    r10 = v2390;

    // 0x140c673fe: mov rsi, qword ptr [r14 + 0xe8]
    rsi = v2051;

    // 0x140c6740c: mov rsi, qword ptr [r14 + 0xf8]
    rsi = v2053;

    // 0x140c6741a: mov rsi, qword ptr [r14 + 0x120]
    rsi = v2057;

    // 0x140c67433: mov rsi, qword ptr [r14 + 0x170]
    rsi = v2049;

    // 0x140c6744f: xor bl, dil
    rbx = t22;

    // 0x140c67452: movzx eax, bl
    rax = t23;

    // 0x140c67455: shl rax, 0x3f
    rax = t24;

    // 0x140c67459: btr rcx, 0x3f
    rcx = t25;

    // 0x140c6745e: or rcx, rax
    rcx = t26;

    // 0x140c67468: sub rdx, rcx
    rdx = t27;

    // 0x140c6746b: mov rax, rdx
    rax = v4282;

    // 0x140c6746e: mov rdi, rdx
    rdi = v4282;

    // 0x140c67471: mov r15, qword ptr [rbp - 0x28]
    r15 = v2852;

    // 0x140c67479: mov r13, qword ptr [rbp - 0x48]
    r13 = v2867;

    // 0x140c6747d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2984;

    // 0x140c67484: sub rdx, rcx
    rdx = t28;

    // 0x140c67487: sub rdx, rax
    rdx = v4312;

    // 0x140c67494: add rsi, rdx
    rsi = t29;

    // 0x140c67497: lea rdx, [rax + rcx]
    rdx = v4273;

    // 0x140c6749b: mov rcx, rdi
    rcx = v4292;

    // 0x140c6749e: sub rcx, rax
    rcx = v4340;

    // 0x140c674a1: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2967;

    // 0x140c674a9: add rdx, rsi
    rdx = v4338;

    // 0x140c674b0: sub rcx, rsi
    rcx = v4342;

    // 0x140c674b7: mov r9, r11
    r9 = v3796;

    // 0x140c67512: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2794;

    // 0x140c67519: mov r14, qword ptr [rbp - 0x18]
    r14 = v2871;

    // 0x140c6751d: mov rax, r14
    rax = v4552;

    // 0x140c67530: mov rdx, r15
    rdx = v4294;

    // 0x140c67537: mov r8, r13
    r8 = v4300;

    // 0x140c6753d: add r11, rcx
    r11 = v4582;

    // 0x140c67554: mov r15, rdi
    r15 = v4543;

    // 0x140c67557: mov rcx, r14
    rcx = v4552;

    // 0x140c6756e: mov r13, rdx
    r13 = v4574;

    // 0x140c67571: add rdi, rax
    rdi = v4611;

    // 0x140c67595: mov r11, rbx
    r11 = v4350;

    // 0x140c675a8: sub rax, rcx
    rax = v4696;

    // 0x140c675bf: mov rbx, r8
    rbx = v4580;

    // 0x140c675c2: add rdi, rcx
    rdi = v4726;

    // 0x140c675c5: add rdi, rdx
    rdi = v4736;

    // 0x140c675f6: mov rax, r14
    rax = v4552;

    // 0x140c675fc: sub rax, rcx
    rax = v4794;

    // 0x140c675ff: mov rdx, rax
    rdx = v4802;

    // 0x140c67612: add r8, rcx
    r8 = v4822;

    // 0x140c67619: add r8, rax
    r8 = v4830;

    // 0x140c67656: mov rbx, rcx
    rbx = v4896;

    // 0x140c67663: mov r9, r12
    r9 = v4155;

    // 0x140c6766d: mov rcx, r9
    rcx = v4917;

    // 0x140c67674: mov r14, r9
    r14 = v4917;

    // 0x140c67682: add rbx, rdx
    rbx = v4904;

    // 0x140c6769d: mov r9, r12
    r9 = v4155;

    // 0x140c676a7: mov rcx, r9
    rcx = v4991;

    // 0x140c676ae: mov rax, r9
    rax = v4991;

    // 0x140c676cc: mov r9, r12
    r9 = v4155;

    // 0x140c676d6: mov rcx, r12
    rcx = v5049;

    // 0x140c676dd: mov rdx, r12
    rdx = v5049;

    // 0x140c67708: mov r15, r9
    r15 = v5040;

    // 0x140c67719: mov rcx, r15
    rcx = v5128;

    // 0x140c67720: mov r12, r15
    r12 = v5128;

    // 0x140c67727: shr r12, cl
    r12 = v5143;

    // 0x140c6776c: mov r15, r9
    r15 = v5040;

    // 0x140c67776: mov rcx, r15
    rcx = v5232;

    // 0x140c6777d: mov r12, r15
    r12 = v5232;

    // 0x140c677a3: mov r10, rcx
    r10 = v5296;

    // 0x140c677b0: mov r9, qword ptr [rbp - 0x58]
    r9 = v4157;

    // 0x140c677b4: mov r15, r9
    r15 = v5302;

    // 0x140c677b7: xor r15, rax
    r15 = t30;

    // 0x140c677ba: imul r15, rax
    r15 = t31;

    // 0x140c677be: mov rcx, r15
    rcx = v5313;

    // 0x140c677c1: shr rcx, 0x3c
    rcx = t32;

    // 0x140c677c5: mov rdx, r15
    rdx = v5313;

    // 0x140c677c8: shr rdx, 0x20
    rdx = t33;

    // 0x140c677cc: shr rdx, cl
    rdx = t34;

    // 0x140c677d6: xor rdx, r15
    rdx = t35;

    // 0x140c677d9: imul rdx, rax
    rdx = t36;

    // 0x140c677e7: mov r14, r9
    r14 = v5302;

    // 0x140c677ea: xor r14, rax
    r14 = t37;

    // 0x140c677ed: imul r14, rax
    r14 = t38;

    // 0x140c677f1: mov rcx, r14
    rcx = v5382;

    // 0x140c677f4: shr rcx, 0x3c
    rcx = t39;

    // 0x140c677f8: mov r15, r14
    r15 = v5382;

    // 0x140c677fb: shr r15, 0x20
    r15 = t40;

    // 0x140c677ff: shr r15, cl
    r15 = t41;

    // 0x140c67802: xor r15, r14
    r15 = t42;

    // 0x140c67805: imul r15, rax
    r15 = t43;

    // 0x140c6780d: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x140c67822: sub r14, rbx
    r14 = v5446;

    // 0x140c67829: xor r15, rdx
    r15 = t44;

    // 0x140c67838: xor r12, r15
    r12 = t45;

    // 0x140c6783b: setne al
    rax = t46;

    // 0x140c6784c: mov r10, r9
    r10 = v5302;

    // 0x140c6784f: xor r10, rax
    r10 = t47;

    // 0x140c67852: imul r10, rax
    r10 = t48;

    // 0x140c67856: mov rcx, r10
    rcx = v5507;

    // 0x140c67859: shr rcx, 0x3c
    rcx = t49;

    // 0x140c6785d: mov r15, r10
    r15 = v5507;

    // 0x140c67860: shr r15, 0x20
    r15 = t50;

    // 0x140c67864: shr r15, cl
    r15 = t51;

    // 0x140c67867: xor r15, r10
    r15 = t52;

    // 0x140c6786a: imul r15, rax
    r15 = t53;

    // 0x140c6786e: xor r15, rdx
    r15 = t54;

    // 0x140c6787d: xor rax, r15
    rax = t55;

    // 0x140c67880: setne cl
    rcx = t56;

    // 0x140c67894: mov r13, r9
    r13 = v5302;

    // 0x140c67897: xor r13, r10
    r13 = t57;

    // 0x140c6789a: imul r13, r10
    r13 = t58;

    // 0x140c6789e: mov rcx, r13
    rcx = v5594;

    // 0x140c678a1: shr rcx, 0x3c
    rcx = t59;

    // 0x140c678a5: mov r15, r13
    r15 = v5594;

    // 0x140c678a8: shr r15, 0x20
    r15 = t60;

    // 0x140c678ac: shr r15, cl
    r15 = t61;

    // 0x140c678af: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4356;

    // 0x140c678b3: mov r11, qword ptr [rbp - 0x60]
    r11 = v4383;

    // 0x140c678bb: xor r15, r13
    r15 = t62;

    // 0x140c678be: imul r15, r10
    r15 = t63;

    // 0x140c678c2: xor r15, rdx
    r15 = t64;

    // 0x140c678d2: xor rcx, r15
    rcx = t65;

    // 0x140c678d5: setne r13b
    r13 = t66;

    // 0x140c678d9: or rax, r12
    rax = t67;

    // 0x140c678de: or rax, rcx
    rax = t68;

    // 0x140c678eb: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4590;

    // 0x140c67908: sete sil
    rsi = t69;

    // 0x140c67916: xor r9, rax
    r9 = t70;

    // 0x140c67919: imul r9, rax
    r9 = t71;

    // 0x140c6791d: mov rcx, r9
    rcx = v5723;

    // 0x140c67920: shr rcx, 0x3c
    rcx = t72;

    // 0x140c67924: mov rdi, r9
    rdi = v5723;

    // 0x140c67927: mov r10, r9
    r10 = v5723;

    // 0x140c6792a: shr rdi, 0x20
    rdi = t73;

    // 0x140c6792e: shr rdi, cl
    rdi = t74;

    // 0x140c6793b: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4950;

    // 0x140c67949: xor rdi, r10
    rdi = t75;

    // 0x140c6794c: imul rdi, rax
    rdi = t76;

    // 0x140c67950: xor rdi, rdx
    rdi = t77;

    // 0x140c67957: add r14, rbx
    r14 = v5422;

    // 0x140c6795a: mov rcx, rdi
    rcx = v5787;

    // 0x140c6795d: sub rcx, r14
    rcx = v5813;

    // 0x140c6796a: add rax, rcx
    rax = t78;

    // 0x140c67971: mov r10, rsi
    r10 = v5769;

    // 0x140c67978: add rax, r14
    rax = v5805;

    // 0x140c6797b: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3379;

    // 0x140c67986: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2967;

    // 0x140c67999: sub rsi, rax
    rsi = v5878;

    // 0x140c679a3: mov rbx, rcx
    rbx = v5888;

    // 0x140c679c5: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3201;

    // 0x140c679cc: xor rdi, rdx
    rdi = v5925;

    // 0x140c679d3: mov rcx, rdi
    rcx = v5936;

    // 0x140c679da: mov r8, rdi
    r8 = v5936;

    // 0x140c679f9: mov rdx, r8
    rdx = v5976;

    // 0x140c679fc: sub rdx, rax
    rdx = v5994;

    // 0x140c679ff: sub rdx, rsi
    rdx = v5996;

    // 0x140c67a0c: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3503;

    // 0x140c67a13: xor r8, rdi
    r8 = v6012;

    // 0x140c67a1a: mov rcx, r8
    rcx = v6023;

    // 0x140c67a21: mov r9, r8
    r9 = v6023;

    // 0x140c67a52: add rdx, rax
    rdx = v5850;

    // 0x140c67a55: mov rdi, r9
    rdi = v6073;

    // 0x140c67a58: sub rdi, rax
    rdi = v6105;

    // 0x140c67a5b: sub rdi, rsi
    rdi = v6107;

    // 0x140c67a5e: sub rdi, rcx
    rdi = v6115;

    // 0x140c67a6b: sub rax, rdx
    rax = v6131;

    // 0x140c67a77: sub rdi, rax
    rdi = v6123;

    // 0x140c67a87: add rdx, qword ptr [rbp - 0xc0]
    rdx = v4116;

    // 0x140c67a8e: add rdx, rax
    rdx = v6165;

    // 0x140c67a9e: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3821;

    // 0x140c67aa9: add rax, rcx
    rax = v6183;

    // 0x140c67aac: mov r8, rax
    r8 = v6197;

    // 0x140c67ab6: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4129;

    // 0x140c67abd: sub rdi, r11
    rdi = v6218;

    // 0x140c67ac0: mov rax, rdi
    rax = v6220;

    // 0x140c67ac8: add r11, rax
    r11 = v6230;

    // 0x140c67acb: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5040;

    // 0x140c67ad2: mov rcx, rsi
    rcx = v6242;

    // 0x140c67ad5: sub rcx, r11
    rcx = v6244;

    // 0x140c67aeb: sub rdx, r11
    rdx = v6260;

    // 0x140c67aee: add r11, rcx
    r11 = v6254;

    // 0x140c67af1: sub rdx, rcx
    rdx = v6264;

    // 0x140c67af4: add rcx, rax
    rcx = v6230;

    // 0x140c67af7: mov rsi, rdi
    rsi = v6220;

    // 0x140c67afa: sub rsi, rcx
    rsi = v6296;

    // 0x140c67b01: add r11, rdx
    r11 = v6306;

    // 0x140c67b04: sub rsi, rdx
    rsi = v6298;

    // 0x140c67b07: mov rcx, r15
    rcx = v5918;

    // 0x140c67b0e: or rcx, rbx
    rcx = v5894;

    // 0x140c67b11: mov rax, rcx
    rax = v6339;

    // 0x140c67b14: mov r14, rcx
    r14 = v6339;

    // 0x140c67b1b: or rax, r9
    rax = v6141;

    // 0x140c67b1e: or rax, r12
    rax = v6191;

    // 0x140c67b21: mov r10, r12
    r10 = v6191;

    // 0x140c67b28: add rsi, r11
    rsi = v6310;

    // 0x140c67b2b: mov rdi, rsi
    rdi = v6381;

    // 0x140c67b38: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3920;

    // 0x140c67b3c: mov rcx, rsi
    rcx = v6393;

    // 0x140c67b3f: and rcx, rax
    rcx = t79;

    // 0x140c67b42: lea rdx, [rsi + 0x102]
    rdx = t80;

    // 0x140c67b49: and rdx, rax
    rdx = t81;

    // 0x140c67b4c: mov rax, rsi
    rax = v6393;

    // 0x140c67b4f: shr rax, 0x21
    rax = t82;

    // 0x140c67b56: mov r12, qword ptr [rbp - 0x98]
    r12 = v2792;

    // 0x140c67b61: adc eax, 0
    rax = t83;

    // 0x140c67b69: shl rax, 0x21
    rax = t84;

    // 0x140c67b6d: or rax, rdx
    rax = t85;

    // 0x140c67b7a: imul rcx, rax
    rcx = t86;

    // 0x140c67b7e: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4142;

    // 0x140c67b85: sub rcx, rdx
    rcx = t87;

    // 0x140c67b8c: mov r11, r9
    r11 = v6141;

    // 0x140c67b9d: imul rax, rdx
    rax = t88;

    // 0x140c67ba1: add rdx, rcx
    rdx = v6483;

    // 0x140c67ba4: sub rax, rcx
    rax = v6512;

    // 0x140c67bab: mov rcx, r10
    rcx = v6375;

    // 0x140c67bae: add rax, rdx
    rax = v6516;

    // 0x140c67bc0: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x140c67bcf: mov rbx, rcx
    rbx = v6536;

    // 0x140c67bd2: or rax, rcx
    rax = v6536;

    // 0x140c67bd5: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3848;

    // 0x140c67bdc: or rdi, r15
    rdi = v6588;

    // 0x140c67bdf: or rdi, rax
    rdi = v6590;

    // 0x140c67bec: imul rcx, rdi
    rcx = v6604;

    // 0x140c67bfd: imul rdx, qword ptr [rbp - 0xa8]
    rdx = v5040;

    // 0x140c67c0a: or r13, qword ptr [rbp - 0x68]
    r13 = t89;

    // 0x140c67c0e: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5570;

    // 0x140c67c15: or r8, r13
    r8 = t90;

    // 0x140c67c18: or r8, qword ptr [rbp - 0x140]
    r8 = t91;

    // 0x140c67c2d: mov r9, qword ptr [rbp - 0x100]
    r9 = v4183;

    // 0x140c67c34: imul rdx, r9
    rdx = t92;

    // 0x140c67c38: or r8, r14
    r8 = v6651;

    // 0x140c67c3b: imul r8, r9
    r8 = t93;

    // 0x140c67c49: imul rsi, r8
    rsi = t94;

    // 0x140c67c4d: add rsi, rdx
    rsi = t95;

    // 0x140c67c50: imul r8, rcx
    r8 = t96;

    // 0x140c67c5e: imul rcx, r9
    rcx = t97;

    // 0x140c67c6c: imul rdx, r9
    rdx = t98;

    // 0x140c67c70: add rcx, r8
    rcx = t99;

    // 0x140c67c73: add rdx, r8
    rdx = t100;

    // 0x140c67c7a: add rsi, rcx
    rsi = v6685;

    // 0x140c67c7d: sub rdx, rcx
    rdx = v6717;

    // 0x140c67c84: add rdx, rsi
    rdx = v6729;

    // 0x140c67c8f: mov r11, qword ptr [rbp - 0x38]
    r11 = v3049;

    // 0x140c67c93: or r11, rax
    r11 = v6768;

    // 0x140c67c96: mov rax, qword ptr [rbp - 0x108]
    rax = v4196;

    // 0x140c67c9d: mov r9, qword ptr [rbp - 0x18]
    r9 = v5699;

    // 0x140c67ca1: sub rax, r9
    rax = v6777;

    // 0x140c67ca4: imul r11, rax
    r11 = v6781;

    // 0x140c67ca8: mov rax, qword ptr [rbp - 0x50]
    rax = v3920;

    // 0x140c67cac: sub rax, r9
    rax = v6793;

    // 0x140c67caf: imul rax, rdi
    rax = v6795;

    // 0x140c67cbd: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3201;

    // 0x140c67cf2: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4250;

    // 0x140c67cf9: sub rsi, r12
    rsi = v6809;

    // 0x140c67cfc: add r11, r9
    r11 = v6789;

    // 0x140c67d03: add rax, r9
    rax = v6803;

    // 0x140c67d14: mov r14, qword ptr [rbp - 0x110]
    r14 = v4235;

    // 0x140c67d1b: imul r11, r14
    r11 = t101;

    // 0x140c67d1f: mov rax, r9
    rax = v6779;

    // 0x140c67d22: sub r14, r9
    r14 = v6883;

    // 0x140c67d25: mov r9, r14
    r9 = v6891;

    // 0x140c67d28: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5342;

    // 0x140c67d30: add rax, r9
    rax = v6903;

    // 0x140c67d33: mov rbx, rax
    rbx = v6907;

    // 0x140c67d3a: mov rax, qword ptr [rbp - 0x20]
    rax = v4209;

    // 0x140c67d3e: sub rax, rbx
    rax = v6928;

    // 0x140c67d41: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5428;

    // 0x140c67d65: add rax, r15
    rax = v6961;

    // 0x140c67d70: mov rax, rbx
    rax = v6938;

    // 0x140c67d73: or rax, rcx
    rax = v6901;

    // 0x140c67d7a: add r12, rax
    r12 = v6995;

    // 0x140c67d7d: sub r8, r12
    r8 = v6811;

    // 0x140c67d80: mov rbx, r12
    rbx = v6999;

    // 0x140c67d83: mov r12, qword ptr [rbp - 0x60]
    r12 = v5769;

    // 0x140c67d8b: add rax, r8
    rax = v7019;

    // 0x140c67d8e: sub rsi, rax
    rsi = v6835;

    // 0x140c67d91: sub rdi, rbx
    rdi = v6817;

    // 0x140c67d94: sub r13, rbx
    r13 = v6823;

    // 0x140c67d97: sub rdx, rbx
    rdx = v6829;

    // 0x140c67d9e: sub rdi, r8
    rdi = v7039;

    // 0x140c67da1: sub r13, r8
    r13 = v7047;

    // 0x140c67da4: sub rdx, r8
    rdx = v7055;

    // 0x140c67da7: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5888;

    // 0x140c67daf: add rax, rdi
    rax = v7091;

    // 0x140c67db2: sub rsi, rdi
    rsi = v7031;

    // 0x140c67db5: sub r13, rdi
    r13 = v7073;

    // 0x140c67db8: sub rdx, rdi
    rdx = v7081;

    // 0x140c67dbb: mov r8, qword ptr [rbp - 0x58]
    r8 = v5918;

    // 0x140c67dc3: add rax, rsi
    rax = v7129;

    // 0x140c67dc6: sub r13, rsi
    r13 = v7111;

    // 0x140c67dc9: sub rdx, rsi
    rdx = v7119;

    // 0x140c67dcc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6141;

    // 0x140c67dd4: add rax, r13
    rax = v7159;

    // 0x140c67dd7: sub rdx, r13
    rdx = v7149;

    // 0x140c67dda: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3821;

    // 0x140c67de5: add rdx, rax
    rdx = v7163;

    // 0x140c67de8: mov r13, qword ptr [rbp - 0x98]
    r13 = v2792;

    // 0x140c67df6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6843;

    // 0x140c67e01: mov rax, rcx
    rax = v7157;

    // 0x140c67e04: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3486;

    // 0x140c67e1d: add rcx, rdx
    rcx = v7221;

    // 0x140c67e2e: mov rsi, rdx
    rsi = v7243;

    // 0x140c67e3f: add rdx, rsi
    rdx = v7247;

    // 0x140c67e46: add rdx, rcx
    rdx = v7233;

    // 0x140c67e50: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6940;

    // 0x140c67e54: add r9, rcx
    r9 = v7286;

    // 0x140c67e57: sub r14, r9
    r14 = v6891;

    // 0x140c67e5a: mov rax, qword ptr [rbp - 0x78]
    rax = v6339;

    // 0x140c67e5e: or rax, r12
    rax = v7017;

    // 0x140c67e69: sub r10, qword ptr [rbp - 0x18]
    r10 = v6561;

    // 0x140c67e6d: sub r10, rcx
    r10 = v7328;

    // 0x140c67e70: sub r10, r14
    r10 = v7336;

    // 0x140c67e8a: mov rax, qword ptr [rbp - 0x70]
    rax = v5787;

    // 0x140c67e8e: sub rcx, rax
    rcx = t102;

    // 0x140c67e91: mov rdx, rbx
    rdx = v7089;

    // 0x140c67e98: add rcx, rax
    rcx = v7364;

    // 0x140c67e9b: mov rax, qword ptr [rbp - 0x90]
    rax = v5976;

    // 0x140c67ea2: sub rax, rcx
    rax = t103;

    // 0x140c67eaf: add rdi, rax
    rdi = t104;

    // 0x140c67eb6: mov r10, r8
    r10 = v7127;

    // 0x140c67ec3: sub r9, rcx
    r9 = t105;

    // 0x140c67ec6: sub r9, rdi
    r9 = v7416;

    // 0x140c67ec9: sub r15, qword ptr [rbp - 0x10]
    r15 = v6957;

    // 0x140c67ed7: add rbx, r15
    rbx = v7440;

    // 0x140c67ede: sub r15, rbx
    r15 = v7432;

    // 0x140c67eeb: add r8, r15
    r8 = v7462;

    // 0x140c67ef2: sub r15, r8
    r15 = v7454;

    // 0x140c67eff: add rsi, r15
    rsi = v7484;

    // 0x140c67f06: mov r10, qword ptr [rbp - 0x28]
    r10 = v6141;

    // 0x140c67f12: sub r15, rsi
    r15 = v7476;

    // 0x140c67f1f: add r14, r15
    r14 = v7516;

    // 0x140c67f26: mov r12, qword ptr [rbp - 0x128]
    r12 = v4222;

    // 0x140c67f3f: add rax, r12
    rax = v7530;

    // 0x140c67f5e: add r12, rdx
    r12 = v7552;

    // 0x140c67f61: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3821;

    // 0x140c67f6c: add r12, rax
    r12 = v7542;

    // 0x140c67f6f: mov r10, qword ptr [rbp - 0x98]
    r10 = v2792;

    // 0x140c67f7d: mov rax, qword ptr [rbp - 0x50]
    rax = v6862;

    // 0x140c67f88: mov rax, qword ptr [rbp - 0x130]
    rax = v3905;

    // 0x140c67f96: mov r12, r10
    r12 = v7584;

    // 0x140c67f99: mov rax, qword ptr [rbp - 0x18]
    rax = v6907;

    // 0x140c67f9d: sub r11, rax
    r11 = v6885;

    // 0x140c67fa0: mov r10, qword ptr [rbp - 0x20]
    r10 = v6940;

    // 0x140c67fa4: add rax, r10
    rax = v7635;

    // 0x140c67fa7: sub r11, r10
    r11 = v7627;

    // 0x140c67faa: mov r10, qword ptr [rbp - 0x38]
    r10 = v7313;

    // 0x140c67fae: add rax, r10
    rax = v7653;

    // 0x140c67fb1: sub r11, r10
    r11 = v7645;

    // 0x140c67fb4: add rax, r13
    rax = v7500;

    // 0x140c67fb7: sub r11, r13
    r11 = v7663;

    // 0x140c67fbe: mov r10, rdx
    r10 = v7570;

    // 0x140c67fc1: add r11, rax
    r11 = v7671;

    // 0x140c67fcc: mov rax, qword ptr [rbp - 0x40]
    rax = v6073;

    // 0x140c67fd0: sub rax, rcx
    rax = t106;

    // 0x140c67fd3: sub rax, rdi
    rax = v7714;

    // 0x140c67fd6: sub rax, r9
    rax = v7722;

    // 0x140c67fd9: mov rdx, rax
    rdx = v7730;

    // 0x140c67fe6: add rax, rdx
    rax = t107;

    // 0x140c67fe9: add rcx, qword ptr [rbp - 0xc0]
    rcx = t108;

    // 0x140c67ff0: add rcx, rdi
    rcx = v7750;

    // 0x140c67ff3: add rcx, r9
    rcx = v7758;

    // 0x140c68000: add rdx, rcx
    rdx = t109;

    // 0x140c68007: add rdx, rax
    rdx = v7776;

    // 0x140c68021: sub r15, r14
    r15 = v7508;

    // 0x140c6802e: add rcx, r15
    rcx = v7821;

    // 0x140c68035: add rax, qword ptr [rbp - 0x120]
    rax = v4170;

    // 0x140c6803c: add rax, qword ptr [rbp - 0x10]
    rax = v7835;

    // 0x140c68040: add rax, rbx
    rax = v7843;

    // 0x140c68043: add rax, r8
    rax = v7851;

    // 0x140c68046: add rax, rsi
    rax = v7859;

    // 0x140c68049: add rax, r14
    rax = v7867;

    // 0x140c6804c: add rax, rcx
    rax = v7875;

    // 0x140c6806a: pop rbp
    rbp = v2057;

    // 0x1403c6fda: mov rsp, r12
    rsp = v7623;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6389;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6538;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6620;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6749;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7185;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7206;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7267;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7576;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7597;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7610;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7693;

    // 0x1401e3398: mov rbp, rcx
    rbp = v7935;

    // 0x1401e33a5: mov r10, rdx
    r10 = v7991;

    // 0x1401e33ac: mov r9, r10
    r9 = v8123;

    // 0x1401e33b3: mov rcx, r10
    rcx = v8123;

    // 0x1401e3563: pop rbx
    rbx = v7985;

    // 0x1401e3564: pop rbp
    rbp = v7977;

    // 0x1401e3565: pop rdi
    rdi = v7987;

    // 0x1401e3566: pop rsi
    rsi = v7955;

    // 0x1401e3567: pop r12
    r12 = v7945;

    // 0x1401e3569: pop r13
    r13 = v7969;

    // 0x1401e356b: pop r14
    r14 = v7947;

    // 0x1401e356d: pop r15
    r15 = v7971;

    // 0x14038d0ae: pop rax
    rax = v8119;

    // 0x14038d0c9: pop rax
    rax = v8417;

    // 0x14038d18b: pop rbx
    rbx = v8170;

    // 0x14038d18c: pop rax
    rax = v8464;

    // 0x14229427c: mov rax, qword ptr [r12]
    rax = v8813;

    // 0x140eed0a9: mov rbp, rsp
    rbp = v8906;

    // 0x140eed0b3: mov rax, qword ptr [r12]
    rax = v8846;

    // 0x140eed0bb: mov rax, qword ptr [r12 + 8]
    rax = v8152;

    // 0x140eed0c7: mov rax, qword ptr [r12 + 0x30]
    rax = v7941;

    // 0x140eed0d0: mov rax, qword ptr [r12 + 0x48]
    rax = v8182;

    // 0x140eed0d9: mov rax, qword ptr [r12 + 0x50]
    rax = v8188;

    // 0x140eed0e2: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v8451;

    // 0x140eed0ee: mov rdi, qword ptr [r12 + 0x198]
    rdi = v8867;

    // 0x140eed108: mov r8, rcx
    r8 = v9025;

    // 0x140eed147: mov rdx, rdi
    rdx = v9006;

    // 0x140eed14e: add rax, qword ptr [r12 + 0x150]
    rax = t110;

    // 0x140eed15e: mov rax, qword ptr [r12 + 0x88]
    rax = v8179;

    // 0x140eed16d: mov rax, qword ptr [r12 + 0xc0]
    rax = v8526;

    // 0x140eed179: mov rax, qword ptr [r12 + 0xe8]
    rax = v8145;

    // 0x140eed185: mov r13, qword ptr [r12 + 0xf0]
    r13 = v8542;

    // 0x140eed194: mov rax, qword ptr [r12 + 0x100]
    rax = v8191;

    // 0x140eed1a3: mov rax, qword ptr [r12 + 0x128]
    rax = v8123;

    // 0x140eed1b2: mov rax, qword ptr [r12 + 0x158]
    rax = v8176;

    // 0x140eed1c1: mov rax, qword ptr [r12 + 0x170]
    rax = v7991;

    // 0x140eed2b3: mov rdx, qword ptr [rbp - 8]
    rdx = v9051;

    // 0x140eed2c7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9025;

    // 0x140eed2f4: mov r10, r11
    r10 = v9574;

    // 0x140eed2fb: mov r13, rcx
    r13 = v9578;

    // 0x140eed364: mov r15, rdx
    r15 = v9568;

    // 0x140eed38f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8967;

    // 0x140eed39d: mov rax, rdx
    rax = v9863;

    // 0x140eed3af: mov r8, rax
    r8 = v9902;

    // 0x140eed3e0: or rcx, r8
    rcx = v9973;

    // 0x140eed3ef: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9006;

    // 0x140eed42c: mov rax, rsi
    rax = v9519;

    // 0x140eed42f: mov r9, rsi
    r9 = v9519;

    // 0x140eed439: mov r11, rdx
    r11 = v10036;

    // 0x140eed440: mov r10, qword ptr [rbp - 0x30]
    r10 = v8993;

    // 0x140eed44b: add rcx, rax
    rcx = v9980;

    // 0x140eed44e: sub rdx, rax
    rdx = v10090;

    // 0x140eed455: mov ecx, dword ptr [rdx + rcx]
    rcx = t111;

    // 0x140eed463: lea eax, [rcx + 1]
    rax = t112;

    // 0x140eed46b: and eax, edx
    rax = t113;

    // 0x140eed471: mov esi, ecx
    rsi = t111;

    // 0x140eed473: shr esi, 0x14
    rsi = t114;

    // 0x140eed479: adc si, 0
    rsi = t115;

    // 0x140eed47d: mov ecx, esi
    rcx = t116;

    // 0x140eed47f: shl ecx, 0x14
    rcx = t117;

    // 0x140eed482: or ecx, eax
    rcx = t118;

    // 0x140eed4e2: add r15, rax
    r15 = v10204;

    // 0x140eed4e5: mov r11, r9
    r11 = v10059;

    // 0x140eed4e8: mov rdx, r10
    rdx = v10086;

    // 0x140eed4ee: mov rax, r11
    rax = v10314;

    // 0x140eed537: mov r9, r8
    r9 = v10389;

    // 0x140eed53e: mov rax, rcx
    rax = v10195;

    // 0x140eed545: neg ecx
    rcx = t119;

    // 0x140eed547: and ecx, r14d
    rcx = t120;

    // 0x140eed54d: sub edi, eax
    rdi = t121;

    // 0x140eed54f: and edi, r14d
    rdi = t122;

    // 0x140eed559: mov r13, r8
    r13 = v10389;

    // 0x140eed56a: sete al
    rax = t123;

    // 0x140eed56f: shr esi, 9
    rsi = t124;

    // 0x140eed572: and esi, 7
    rsi = t125;

    // 0x140eed579: setne al
    rax = t126;

    // 0x140eed57c: sub r13d, esi
    r13 = t127;

    // 0x140eed57f: sub r13d, eax
    r13 = t128;

    // 0x140eed582: mov ecx, r13d
    rcx = t128;

    // 0x140eed585: and ecx, r14d
    rcx = t129;

    // 0x140eed588: add esi, eax
    rsi = t130;

    // 0x140eed58a: neg esi
    rsi = t131;

    // 0x140eed58c: and r14d, esi
    r14 = t132;

    // 0x140eed592: seta r14b
    r14 = t133;

    // 0x140eed596: or r14b, dl
    r14 = t133;

    // 0x140eed599: add r14b, r9b
    r14 = t133;

    // 0x140eed59e: setne cl
    rcx = t134;

    // 0x140eed5a1: sete dl
    rdx = t135;

    // 0x140eed5a4: and al, dl
    rax = t136;

    // 0x140eed5a6: or al, cl
    rax = t137;

    // 0x140eed5a8: sub r14b, al
    r14 = t138;

    // 0x140eed5ab: shl r13, 0x1d
    r13 = t139;

    // 0x140eed5af: or rdi, r13
    rdi = t140;

    // 0x140eed5bc: and rdi, rax
    rdi = t141;

    // 0x140eed5bf: movzx eax, r14b
    rax = t142;

    // 0x140eed5c3: shl rax, 0x3a
    rax = t143;

    // 0x140eed5c7: or rdi, rax
    rdi = t144;

    // 0x140eed5d4: mov rdx, rdi
    rdx = v10679;

    // 0x140eed5d7: xor rdx, rax
    rdx = t145;

    // 0x140eed5da: imul rdx, rax
    rdx = t146;

    // 0x140eed5de: mov rcx, rdx
    rcx = v10697;

    // 0x140eed5e1: shr rcx, 0x3c
    rcx = t147;

    // 0x140eed5e5: mov r13, rdx
    r13 = v10697;

    // 0x140eed5e8: shr r13, 0x20
    r13 = t148;

    // 0x140eed5ec: shr r13, cl
    r13 = t149;

    // 0x140eed5ef: xor r13, rdx
    r13 = t150;

    // 0x140eed5f2: imul r13, rax
    r13 = t151;

    // 0x140eed600: mov rdx, rdi
    rdx = v10679;

    // 0x140eed603: xor rdx, rax
    rdx = t152;

    // 0x140eed606: imul rdx, rax
    rdx = t153;

    // 0x140eed60a: mov rcx, rdx
    rcx = v10748;

    // 0x140eed60d: shr rcx, 0x3c
    rcx = t154;

    // 0x140eed611: mov r9, rdx
    r9 = v10748;

    // 0x140eed614: shr r9, 0x20
    r9 = t155;

    // 0x140eed618: shr r9, cl
    r9 = t156;

    // 0x140eed61b: xor r9, rdx
    r9 = t157;

    // 0x140eed61e: imul r9, rax
    r9 = t158;

    // 0x140eed622: xor r9, r13
    r9 = t159;

    // 0x140eed62f: xor rsi, r9
    rsi = t160;

    // 0x140eed63c: mov rdx, rdi
    rdx = v10679;

    // 0x140eed63f: xor rdx, rax
    rdx = t161;

    // 0x140eed642: imul rdx, rax
    rdx = t162;

    // 0x140eed646: mov rcx, rdx
    rcx = v10815;

    // 0x140eed649: shr rcx, 0x3c
    rcx = t163;

    // 0x140eed64d: mov r9, rdx
    r9 = v10815;

    // 0x140eed650: shr r9, 0x20
    r9 = t164;

    // 0x140eed654: shr r9, cl
    r9 = t165;

    // 0x140eed657: xor r9, rdx
    r9 = t166;

    // 0x140eed65a: imul r9, rax
    r9 = t167;

    // 0x140eed65e: xor r9, r13
    r9 = t168;

    // 0x140eed66b: xor rdx, r9
    rdx = t169;

    // 0x140eed678: xor rdi, rax
    rdi = t170;

    // 0x140eed67b: imul rdi, rax
    rdi = t171;

    // 0x140eed67f: mov rcx, rdi
    rcx = v10880;

    // 0x140eed682: shr rcx, 0x3c
    rcx = t172;

    // 0x140eed686: mov r9, rdi
    r9 = v10880;

    // 0x140eed689: shr r9, 0x20
    r9 = t173;

    // 0x140eed68d: shr r9, cl
    r9 = t174;

    // 0x140eed690: or rdx, rsi
    rdx = t175;

    // 0x140eed693: xor r9, rdi
    r9 = t176;

    // 0x140eed696: imul r9, rax
    r9 = t177;

    // 0x140eed69a: xor r9, r13
    r9 = t178;

    // 0x140eed6a7: xor rax, r9
    rax = t179;

    // 0x140eed6aa: and r14b, 0x20
    r14 = t180;

    // 0x140eed6ae: shr r14b, 5
    r14 = t181;

    // 0x140eed6b9: xor cl, r14b
    rcx = t182;

    // 0x140eed6bf: xor cl, r14b
    rcx = t182;

    // 0x140eed6c2: or rax, rdx
    rax = t183;

    // 0x140eed6c5: mov rax, qword ptr [rbp - 0x48]
    rax = v10195;

    // 0x140eed6d4: not cl
    rcx = t184;

    // 0x140eed6d6: setne al
    rax = t185;

    // 0x140eed6d9: and al, cl
    rax = t186;

    // 0x140eed6de: xor cl, al
    rcx = t187;

    // 0x140eed6e3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9530;

    // 0x140eed6ea: sub rdx, r10
    rdx = v11034;

    // 0x140eed6ed: mov rsi, rdx
    rsi = v11042;

    // 0x140eed6fd: xor cl, al
    rcx = t187;

    // 0x140eed6ff: movzx eax, cl
    rax = t188;

    // 0x140eed709: imul r12, rax
    r12 = t189;

    // 0x140eed70d: add rdx, r12
    rdx = t190;

    // 0x140eed710: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8993;

    // 0x140eed717: add r15, r10
    r15 = v11098;

    // 0x140eed71a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9025;

    // 0x140eed722: add r15, rdx
    r15 = v11106;

    // 0x140eed72f: mov r14, qword ptr [rbp - 0x38]
    r14 = v9006;

    // 0x140eed753: mov r12, qword ptr [rbp - 0x20]
    r12 = v10036;

    // 0x140eed75e: sub r11, rdx
    r11 = v11172;

    // 0x140eed771: add rax, rdx
    rax = v11198;

    // 0x140eed779: add rax, rcx
    rax = v11206;

    // 0x140eed7bb: add rdx, rsi
    rdx = v11272;

    // 0x140eed7be: mov r9, qword ptr [rbp - 0x40]
    r9 = v9110;

    // 0x140eed7c2: mov rsi, r13
    rsi = v10996;

    // 0x140eed7c5: sub rsi, r9
    rsi = t191;

    // 0x140eed7d2: add rcx, rsi
    rcx = t192;

    // 0x140eed7d5: mov rsi, qword ptr [rbp - 8]
    rsi = v10259;

    // 0x140eed7d9: or rsi, rdi
    rsi = v11314;

    // 0x140eed7dc: imul rsi, rcx
    rsi = v11306;

    // 0x140eed7e0: mov r10, rsi
    r10 = v11323;

    // 0x140eed7ed: mov r13, qword ptr [rbp - 0x50]
    r13 = v8980;

    // 0x140eed7f1: mov r8, r13
    r8 = v11331;

    // 0x140eed7f4: xor r8, rdi
    r8 = t193;

    // 0x140eed7f7: imul r8, rdi
    r8 = t194;

    // 0x140eed7fb: mov rcx, r8
    rcx = v11342;

    // 0x140eed7fe: shr rcx, 0x3c
    rcx = t195;

    // 0x140eed802: mov rsi, r8
    rsi = v11342;

    // 0x140eed805: shr rsi, 0x20
    rsi = t196;

    // 0x140eed809: shr rsi, cl
    rsi = t197;

    // 0x140eed80c: add r10, r9
    r10 = t198;

    // 0x140eed816: xor rsi, r8
    rsi = t199;

    // 0x140eed819: imul rsi, rdi
    rsi = t200;

    // 0x140eed827: mov r8, r13
    r8 = v11331;

    // 0x140eed82a: xor r8, rdi
    r8 = t201;

    // 0x140eed82d: imul r8, rdi
    r8 = t202;

    // 0x140eed831: mov rcx, r8
    rcx = v11412;

    // 0x140eed834: shr rcx, 0x3c
    rcx = t203;

    // 0x140eed838: mov r9, r8
    r9 = v11412;

    // 0x140eed83b: shr r9, 0x20
    r9 = t204;

    // 0x140eed83f: shr r9, cl
    r9 = t205;

    // 0x140eed842: xor r9, r8
    r9 = t206;

    // 0x140eed845: mov r11, r9
    r11 = v11441;

    // 0x140eed852: mov r10, r13
    r10 = v11331;

    // 0x140eed855: xor r10, r9
    r10 = t207;

    // 0x140eed858: imul r10, r9
    r10 = t208;

    // 0x140eed85c: mov rcx, r10
    rcx = v11461;

    // 0x140eed85f: shr rcx, 0x3c
    rcx = t209;

    // 0x140eed863: mov r8, r10
    r8 = v11461;

    // 0x140eed866: shr r8, 0x20
    r8 = t210;

    // 0x140eed86a: shr r8, cl
    r8 = t211;

    // 0x140eed86d: imul r11, rdi
    r11 = t212;

    // 0x140eed871: xor r8, r10
    r8 = t213;

    // 0x140eed874: imul r8, r9
    r8 = t214;

    // 0x140eed878: xor r8, rsi
    r8 = t215;

    // 0x140eed885: mov r9, r13
    r9 = v11331;

    // 0x140eed888: xor r9, rdi
    r9 = t216;

    // 0x140eed88b: imul r9, rdi
    r9 = t217;

    // 0x140eed88f: mov rcx, r9
    rcx = v11523;

    // 0x140eed892: shr rcx, 0x3c
    rcx = t218;

    // 0x140eed896: mov r10, r9
    r10 = v11523;

    // 0x140eed899: shr r10, 0x20
    r10 = t219;

    // 0x140eed89d: shr r10, cl
    r10 = t220;

    // 0x140eed8aa: xor rcx, r8
    rcx = t221;

    // 0x140eed8ad: xor r10, r9
    r10 = t222;

    // 0x140eed8b0: imul r10, rdi
    r10 = t223;

    // 0x140eed8b4: xor r10, rsi
    r10 = t224;

    // 0x140eed8c1: xor rdi, r10
    rdi = t225;

    // 0x140eed8d6: mov r8, r11
    r8 = v11490;

    // 0x140eed8d9: xor r8, rsi
    r8 = t226;

    // 0x140eed8ea: add r11, r8
    r11 = t227;

    // 0x140eed8ef: or rdi, rcx
    rdi = t228;

    // 0x140eed8f2: sete bl
    rbx = t229;

    // 0x140eed8ff: mov r8, r13
    r8 = v11331;

    // 0x140eed902: xor r8, rdi
    r8 = t230;

    // 0x140eed905: imul r8, rdi
    r8 = t231;

    // 0x140eed909: mov rcx, r8
    rcx = v11669;

    // 0x140eed90c: shr rcx, 0x3c
    rcx = t232;

    // 0x140eed910: mov r9, r8
    r9 = v11669;

    // 0x140eed913: shr r9, 0x20
    r9 = t233;

    // 0x140eed917: shr r9, cl
    r9 = t234;

    // 0x140eed91a: xor r9, r8
    r9 = t235;

    // 0x140eed91d: imul r9, rdi
    r9 = t236;

    // 0x140eed921: xor r9, rsi
    r9 = t237;

    // 0x140eed933: sete sil
    rsi = t238;

    // 0x140eed937: mov r9, rsi
    r9 = v11733;

    // 0x140eed944: mov r8, r13
    r8 = v11331;

    // 0x140eed947: xor r8, rsi
    r8 = t239;

    // 0x140eed94a: imul r8, rsi
    r8 = t240;

    // 0x140eed94e: mov rcx, r8
    rcx = v11748;

    // 0x140eed951: shr rcx, 0x3c
    rcx = t241;

    // 0x140eed955: mov rdi, r8
    rdi = v11748;

    // 0x140eed958: shr rdi, 0x20
    rdi = t242;

    // 0x140eed95c: shr rdi, cl
    rdi = t243;

    // 0x140eed95f: and r9d, ebx
    r9 = t244;

    // 0x140eed966: xor rdi, r8
    rdi = t245;

    // 0x140eed969: imul rdi, rsi
    rdi = t246;

    // 0x140eed977: mov r8, r13
    r8 = v11331;

    // 0x140eed97a: xor r8, rsi
    r8 = t247;

    // 0x140eed97d: imul r8, rsi
    r8 = t248;

    // 0x140eed981: mov rcx, r8
    rcx = v11818;

    // 0x140eed984: shr rcx, 0x3c
    rcx = t249;

    // 0x140eed988: mov r10, r8
    r10 = v11818;

    // 0x140eed98b: shr r10, 0x20
    r10 = t250;

    // 0x140eed98f: shr r10, cl
    r10 = t251;

    // 0x140eed992: xor r10, r8
    r10 = t252;

    // 0x140eed995: imul r10, rsi
    r10 = t253;

    // 0x140eed999: imul r11, r9
    r11 = t254;

    // 0x140eed9b1: sub r9, r11
    r9 = t255;

    // 0x140eed9b8: xor r10, rdi
    r10 = t256;

    // 0x140eed9c7: xor rsi, r10
    rsi = t257;

    // 0x140eed9ca: setne cl
    rcx = t258;

    // 0x140eed9de: mov r10, r13
    r10 = v11331;

    // 0x140eed9e1: xor r10, r8
    r10 = t259;

    // 0x140eed9e4: imul r10, r8
    r10 = t260;

    // 0x140eed9e8: mov rcx, r10
    rcx = v11943;

    // 0x140eed9eb: shr rcx, 0x3c
    rcx = t261;

    // 0x140eed9ef: mov rbx, r10
    rbx = v11943;

    // 0x140eed9f2: shr rbx, 0x20
    rbx = t262;

    // 0x140eed9f6: shr rbx, cl
    rbx = t263;

    // 0x140eed9f9: xor rbx, r10
    rbx = t264;

    // 0x140eed9fc: imul rbx, r8
    rbx = t265;

    // 0x140eeda00: xor rbx, rdi
    rbx = t266;

    // 0x140eeda0f: xor r8, rbx
    r8 = t267;

    // 0x140eeda12: setne cl
    rcx = t268;

    // 0x140eeda26: mov rbx, r13
    rbx = v11331;

    // 0x140eeda29: xor rbx, r10
    rbx = t269;

    // 0x140eeda2c: imul rbx, r10
    rbx = t270;

    // 0x140eeda30: mov rcx, rbx
    rcx = v12030;

    // 0x140eeda33: shr rcx, 0x3c
    rcx = t271;

    // 0x140eeda37: mov r12, rbx
    r12 = v12030;

    // 0x140eeda3a: shr r12, 0x20
    r12 = t272;

    // 0x140eeda3e: shr r12, cl
    r12 = t273;

    // 0x140eeda41: xor r12, rbx
    r12 = t274;

    // 0x140eeda44: imul r12, r10
    r12 = t275;

    // 0x140eeda48: xor r12, rdi
    r12 = t276;

    // 0x140eeda58: xor rcx, r12
    rcx = t277;

    // 0x140eeda5b: setne r10b
    r10 = t278;

    // 0x140eeda66: or r8, rsi
    r8 = t279;

    // 0x140eeda6b: or r8, rcx
    r8 = t280;

    // 0x140eeda7c: sete sil
    rsi = t281;

    // 0x140eeda80: mov r10, rsi
    r10 = v12131;

    // 0x140eeda8d: mov r8, r13
    r8 = v11331;

    // 0x140eeda90: xor r8, rsi
    r8 = t282;

    // 0x140eeda93: imul r8, rsi
    r8 = t283;

    // 0x140eeda97: mov rcx, r8
    rcx = v12146;

    // 0x140eeda9a: shr rcx, 0x3c
    rcx = t284;

    // 0x140eeda9e: mov r15, r8
    r15 = v12146;

    // 0x140eedaa1: shr r15, 0x20
    r15 = t285;

    // 0x140eedaa5: shr r15, cl
    r15 = t286;

    // 0x140eedab6: mov rcx, r10
    rcx = v12133;

    // 0x140eedac3: xor r15, r8
    r15 = t287;

    // 0x140eedac6: imul r15, rsi
    r15 = t288;

    // 0x140eedaca: xor r15, rdi
    r15 = t289;

    // 0x140eedad4: add r9, r11
    r9 = v11858;

    // 0x140eedad7: mov rax, r15
    rax = v12219;

    // 0x140eedada: sub rax, r9
    rax = t290;

    // 0x140eedae7: add r10, rax
    r10 = t291;

    // 0x140eedaee: add r10, r9
    r10 = v12237;

    // 0x140eedafb: mov r8, qword ptr [rbp - 0xd0]
    r8 = v9133;

    // 0x140eedb02: mov rsi, r8
    rsi = v12279;

    // 0x140eedb05: xor rsi, rax
    rsi = t292;

    // 0x140eedb08: imul rsi, rax
    rsi = t293;

    // 0x140eedb0c: mov rcx, rsi
    rcx = v12290;

    // 0x140eedb0f: shr rcx, 0x3c
    rcx = t294;

    // 0x140eedb13: mov rdx, rsi
    rdx = v12290;

    // 0x140eedb16: shr rdx, 0x20
    rdx = t295;

    // 0x140eedb1a: shr rdx, cl
    rdx = t296;

    // 0x140eedb27: mov r11, r8
    r11 = v12279;

    // 0x140eedb2a: xor r11, r9
    r11 = t297;

    // 0x140eedb2d: imul r11, r9
    r11 = t298;

    // 0x140eedb31: mov rcx, r11
    rcx = v12330;

    // 0x140eedb34: shr rcx, 0x3c
    rcx = t299;

    // 0x140eedb38: mov rdi, r11
    rdi = v12330;

    // 0x140eedb3b: shr rdi, 0x20
    rdi = t300;

    // 0x140eedb3f: shr rdi, cl
    rdi = t301;

    // 0x140eedb42: xor rdx, rsi
    rdx = t302;

    // 0x140eedb45: imul rdx, rax
    rdx = t303;

    // 0x140eedb49: xor rdi, r11
    rdi = t304;

    // 0x140eedb4c: imul rdi, r9
    rdi = t305;

    // 0x140eedb50: xor rdx, rdi
    rdx = t306;

    // 0x140eedb5d: xor rax, rdx
    rax = t307;

    // 0x140eedb6a: mov rsi, r8
    rsi = v12279;

    // 0x140eedb6d: xor rsi, rdx
    rsi = t308;

    // 0x140eedb70: imul rsi, rdx
    rsi = t309;

    // 0x140eedb74: mov rcx, rsi
    rcx = v12408;

    // 0x140eedb77: shr rcx, 0x3c
    rcx = t310;

    // 0x140eedb7b: mov r9, rsi
    r9 = v12408;

    // 0x140eedb7e: shr r9, 0x20
    r9 = t311;

    // 0x140eedb82: shr r9, cl
    r9 = t312;

    // 0x140eedb85: xor r9, rsi
    r9 = t313;

    // 0x140eedb88: imul r9, rdx
    r9 = t314;

    // 0x140eedb8c: xor r9, rdi
    r9 = t315;

    // 0x140eedb99: xor rdx, r9
    rdx = t316;

    // 0x140eedba6: mov r9, r8
    r9 = v12279;

    // 0x140eedba9: xor r9, rsi
    r9 = t317;

    // 0x140eedbac: imul r9, rsi
    r9 = t318;

    // 0x140eedbb0: mov rcx, r9
    rcx = v12475;

    // 0x140eedbb3: shr rcx, 0x3c
    rcx = t319;

    // 0x140eedbb7: mov r11, r9
    r11 = v12475;

    // 0x140eedbba: shr r11, 0x20
    r11 = t320;

    // 0x140eedbbe: shr r11, cl
    r11 = t321;

    // 0x140eedbc1: or rdx, rax
    rdx = t322;

    // 0x140eedbc4: xor r11, r9
    r11 = t323;

    // 0x140eedbc7: imul r11, rsi
    r11 = t324;

    // 0x140eedbcb: xor r11, rdi
    r11 = t325;

    // 0x140eedbd8: xor rax, r11
    rax = t326;

    // 0x140eedbdb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10289;

    // 0x140eedbee: sub r12, r10
    r12 = t327;

    // 0x140eedbfc: or rax, rdx
    rax = t328;

    // 0x140eedc04: sete al
    rax = t329;

    // 0x140eedc09: mov r9, rax
    r9 = v12587;

    // 0x140eedc1a: mov rdx, r8
    rdx = v12279;

    // 0x140eedc1d: xor rdx, rax
    rdx = t330;

    // 0x140eedc20: imul rdx, rax
    rdx = t331;

    // 0x140eedc24: mov rcx, rdx
    rcx = v12618;

    // 0x140eedc27: shr rcx, 0x3c
    rcx = t332;

    // 0x140eedc2b: mov rsi, rdx
    rsi = v12618;

    // 0x140eedc2e: shr rsi, 0x20
    rsi = t333;

    // 0x140eedc32: shr rsi, cl
    rsi = t334;

    // 0x140eedc35: xor rsi, rdx
    rsi = t335;

    // 0x140eedc38: imul rsi, rax
    rsi = t336;

    // 0x140eedc3c: xor rsi, rdi
    rsi = t337;

    // 0x140eedc43: mov rcx, rsi
    rcx = v12658;

    // 0x140eedc46: sub rcx, r10
    rcx = t338;

    // 0x140eedc49: sub rcx, r12
    rcx = v12678;

    // 0x140eedc56: add rax, rcx
    rax = t339;

    // 0x140eedc60: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9025;

    // 0x140eedc6b: lea rcx, [r10 + r12]
    rcx = v12269;

    // 0x140eedc6f: add rcx, rax
    rcx = v12721;

    // 0x140eedc7c: sub rdx, rcx
    rdx = t340;

    // 0x140eedc83: add rcx, rdx
    rcx = v12723;

    // 0x140eedc90: sub rsi, rcx
    rsi = t341;

    // 0x140eedc93: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11071;

    // 0x140eedc9a: and cl, dil
    rcx = t342;

    // 0x140eedc9d: add r10, qword ptr [rbp - 0x80]
    r10 = t343;

    // 0x140eedca1: add r10, r12
    r10 = v12772;

    // 0x140eedca4: add r10, rax
    r10 = v12780;

    // 0x140eedca7: add r10, rdx
    r10 = v12788;

    // 0x140eedcb5: add r10, rsi
    r10 = v12796;

    // 0x140eedcb8: mov rax, rbx
    rax = v12129;

    // 0x140eedce7: add r15, rbx
    r15 = v12129;

    // 0x140eedcea: sub r12, rbx
    r12 = v12843;

    // 0x140eedced: mov esi, r8d
    rsi = t344;

    // 0x140eedcf5: and esi, edx
    rsi = t345;

    // 0x140eedcfc: mov ecx, r8d
    rcx = t346;

    // 0x140eedcff: and ecx, eax
    rcx = t347;

    // 0x140eedd01: add ecx, ecx
    rcx = t348;

    // 0x140eedd03: add eax, r8d
    rax = t349;

    // 0x140eedd06: and eax, edx
    rax = t350;

    // 0x140eedd08: neg ecx
    rcx = t351;

    // 0x140eedd0a: lea edi, [r8 + rcx]
    rdi = t352;

    // 0x140eedd0e: add edi, 0x38e596
    rdi = t353;

    // 0x140eedd14: and edi, edx
    rdi = t354;

    // 0x140eedd16: mov r13, r8
    r13 = v12279;

    // 0x140eedd19: shr r13, 0x1a
    r13 = t355;

    // 0x140eedd1d: mov r9d, r13d
    r9 = t356;

    // 0x140eedd20: and r9d, edx
    r9 = t357;

    // 0x140eedd23: mov rcx, r8
    rcx = v12279;

    // 0x140eedd26: shr rcx, 0x19
    rcx = t358;

    // 0x140eedd2a: and ecx, 0x710dce
    rcx = t359;

    // 0x140eedd34: seta bl
    rbx = t360;

    // 0x140eedd39: adc r13d, 0x3886e7
    r13 = t361;

    // 0x140eedd40: mov eax, r13d
    rax = t361;

    // 0x140eedd43: sub eax, ecx
    rax = t362;

    // 0x140eedd45: sub eax, ebx
    rax = t363;

    // 0x140eedd47: mov esi, eax
    rsi = t363;

    // 0x140eedd49: shl rax, 0x1a
    rax = t364;

    // 0x140eedd4d: or rdi, rax
    rdi = t365;

    // 0x140eedd50: and esi, edx
    rsi = t366;

    // 0x140eedd52: and r13d, edx
    r13 = t367;

    // 0x140eedd55: mov rax, r8
    rax = v12279;

    // 0x140eedd58: shr rax, 0x34
    rax = t368;

    // 0x140eedd5c: shr r8, 0x33
    r8 = t369;

    // 0x140eedd60: and r8d, 0x850
    r8 = t370;

    // 0x140eedd6c: seta dl
    rdx = t371;

    // 0x140eedd71: or ecx, ebx
    rcx = t372;

    // 0x140eedd73: sete sil
    rsi = t373;

    // 0x140eedd77: and esi, ebx
    rsi = t374;

    // 0x140eedd79: or esi, edx
    rsi = t375;

    // 0x140eedd7b: or esi, r8d
    rsi = t376;

    // 0x140eedd81: adc ax, 0
    rax = t377;

    // 0x140eedd8f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v11371;

    // 0x140eedd9d: sub eax, esi
    rax = t378;

    // 0x140eedda9: and rdi, rcx
    rdi = t379;

    // 0x140eeddac: add eax, 0xc28
    rax = t380;

    // 0x140eeddb1: shl rax, 0x34
    rax = t381;

    // 0x140eeddb5: or rdi, rax
    rdi = t382;

    // 0x140eeddc2: imul rcx, rdi
    rcx = t383;

    // 0x140eeddc6: lea rsi, [r12 + rdi]
    rsi = v13228;

    // 0x140eeddca: add rcx, r12
    rcx = v13237;

    // 0x140eeddd7: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v8941;

    // 0x140eedde2: add rax, r12
    rax = v12873;

    // 0x140eeddf3: add rdi, r12
    rdi = v12873;

    // 0x140eeddf6: add rdx, r12
    rdx = v12873;

    // 0x140eeddf9: mov r8, qword ptr [rbp - 0x40]
    r8 = v11864;

    // 0x140eede01: add r15, rsi
    r15 = v13291;

    // 0x140eede04: sub rcx, rsi
    rcx = v13243;

    // 0x140eede07: sub rax, rsi
    rax = v13259;

    // 0x140eede0a: sub rdi, rsi
    rdi = v13273;

    // 0x140eede0d: sub rdx, rsi
    rdx = v13281;

    // 0x140eede10: mov rsi, qword ptr [rbp - 0x90]
    rsi = v12190;

    // 0x140eede1b: add r15, rcx
    r15 = v13337;

    // 0x140eede1e: sub rax, rcx
    rax = v13311;

    // 0x140eede21: sub rdi, rcx
    rdi = v13319;

    // 0x140eede24: sub rdx, rcx
    rdx = v13327;

    // 0x140eede27: mov rbx, qword ptr [rbp - 0x20]
    rbx = v12559;

    // 0x140eede2f: add r15, rax
    r15 = v13375;

    // 0x140eede32: sub rdi, rax
    rdi = v13357;

    // 0x140eede35: sub rdx, rax
    rdx = v13365;

    // 0x140eede38: mov rax, rdi
    rax = v13387;

    // 0x140eede3b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12587;

    // 0x140eede43: add r15, rax
    r15 = v13407;

    // 0x140eede46: sub rdx, rax
    rdx = v13395;

    // 0x140eede49: sub rdi, rax
    rdi = v13387;

    // 0x140eede50: add r15, rdx
    r15 = v13435;

    // 0x140eede53: sub rdi, rdx
    rdi = v13427;

    // 0x140eede56: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12804;

    // 0x140eede5e: add rdi, r15
    rdi = v13439;

    // 0x140eede6b: add rax, r10
    rax = t384;

    // 0x140eede6e: add rax, 0x70b90
    rax = t385;

    // 0x140eede78: mov r12, qword ptr [rbp - 0x68]
    r12 = v8809;

    // 0x140eede8e: mov r9, qword ptr [rbp - 8]
    r9 = v10259;

    // 0x140eede92: or r9, r14
    r9 = v13533;

    // 0x140eede95: or r9, rax
    r9 = v13535;

    // 0x140eede98: or r9, rcx
    r9 = v13542;

    // 0x140eede9b: mov r15, rcx
    r15 = v13405;

    // 0x140eede9e: or r9, rdx
    r9 = v13549;

    // 0x140eedeaf: imul rax, r9
    rax = v13576;

    // 0x140eedec0: imul rcx, qword ptr [rbp - 0x58]
    rcx = v8954;

    // 0x140eedeca: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11919;

    // 0x140eeded1: mov rax, rcx
    rax = v13607;

    // 0x140eeded4: mov r9, qword ptr [rbp - 0x98]
    r9 = v12093;

    // 0x140eededb: or rax, r9
    rax = t386;

    // 0x140eedede: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v12006;

    // 0x140eedee5: mov r12, rdx
    r12 = v13620;

    // 0x140eedee8: or r12, rax
    r12 = t387;

    // 0x140eedeeb: or cl, r9b
    rcx = t388;

    // 0x140eedeee: mov rax, qword ptr [rbp - 0xd8]
    rax = v10006;

    // 0x140eedef5: or r12, rax
    r12 = t389;

    // 0x140eedefb: or dl, al
    rdx = t390;

    // 0x140eedefd: mov rax, rdx
    rax = v13654;

    // 0x140eedf00: or al, cl
    rax = t391;

    // 0x140eedf02: and al, dil
    rax = t392;

    // 0x140eedf05: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v12219;

    // 0x140eedf0c: sub rcx, qword ptr [rbp - 0x30]
    rcx = t393;

    // 0x140eedf1a: add r11, rcx
    r11 = t394;

    // 0x140eedf1d: mov rdi, r15
    rdi = v13556;

    // 0x140eedf20: or rdi, rbx
    rdi = v13373;

    // 0x140eedf23: or r12, rdi
    r12 = v13640;

    // 0x140eedf26: movzx r10d, al
    r10 = t395;

    // 0x140eedf2a: or r10, r14
    r10 = v13715;

    // 0x140eedf2d: or r10, rdi
    r10 = v13717;

    // 0x140eedf30: mov rcx, rsi
    rcx = v13335;

    // 0x140eedf33: or rdi, rsi
    rdi = v13335;

    // 0x140eedf44: imul rsi, qword ptr [rbp - 0x18]
    rsi = t396;

    // 0x140eedf53: add r13, rsi
    r13 = t397;

    // 0x140eedf5a: sub rsi, r13
    rsi = v13746;

    // 0x140eedf67: lea rax, [rsi + rdx]
    rax = t398;

    // 0x140eedf73: mov r9, qword ptr [rbp - 0x70]
    r9 = v9159;

    // 0x140eedf97: add rdx, r9
    rdx = v13791;

    // 0x140eedfa8: add rcx, r8
    rcx = v13805;

    // 0x140eedfaf: add rdx, rcx
    rdx = v13831;

    // 0x140eedfb2: sub r8, rcx
    r8 = v13805;

    // 0x140eedfc3: mov rcx, r8
    rcx = v13843;

    // 0x140eedfca: add rdx, rcx
    rdx = v13859;

    // 0x140eedfcd: add r9, r8
    r9 = v13843;

    // 0x140eedfd0: sub r9, rcx
    r9 = v13871;

    // 0x140eedfd3: sub r8, rcx
    r8 = v13843;

    // 0x140eedfd6: mov r15, r14
    r15 = v12719;

    // 0x140eedfdd: add rdx, r9
    rdx = v13897;

    // 0x140eedfe0: sub r8, r9
    r8 = v13887;

    // 0x140eedfe3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12804;

    // 0x140eedfeb: add r8, rdx
    r8 = v13901;

    // 0x140eedfee: mov rax, qword ptr [rbp - 0x68]
    rax = v8809;

    // 0x140eee003: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v9172;

    // 0x140eee00a: mov rdx, rbx
    rdx = v13946;

    // 0x140eee011: imul r12, rbx
    r12 = t399;

    // 0x140eee023: imul r9, r12
    r9 = t400;

    // 0x140eee027: add r9, rdx
    r9 = t401;

    // 0x140eee032: imul rdx, r12
    rdx = t402;

    // 0x140eee036: add rdx, rbx
    rdx = t403;

    // 0x140eee043: mov rbx, qword ptr [rbp - 0x48]
    rbx = v10195;

    // 0x140eee047: imul r8, rbx
    r8 = t404;

    // 0x140eee04b: imul rbx, r14
    rbx = t405;

    // 0x140eee04f: add r8, rdx
    r8 = t406;

    // 0x140eee052: add rbx, rdx
    rbx = t407;

    // 0x140eee059: mov r14, r15
    r14 = v13895;

    // 0x140eee05c: add r9, r8
    r9 = v13966;

    // 0x140eee05f: sub rbx, r8
    rbx = v14012;

    // 0x140eee066: add rbx, r9
    rbx = v14026;

    // 0x140eee069: mov r15, rax
    r15 = v13931;

    // 0x140eee073: or r10, rcx
    r10 = v13724;

    // 0x140eee076: mov rbx, rcx
    rbx = v13917;

    // 0x140eee083: imul rcx, r10
    rcx = t408;

    // 0x140eee091: add rax, rcx
    rax = t409;

    // 0x140eee094: imul rax, qword ptr [rbp - 0xf8]
    rax = t410;

    // 0x140eee0ad: mov rdx, qword ptr [rbp - 8]
    rdx = v13558;

    // 0x140eee0b1: imul rax, rdx
    rax = v14107;

    // 0x140eee0db: imul rax, rdx
    rax = v14140;

    // 0x140eee0ec: imul rcx, qword ptr [rbp - 0x108]
    rcx = v9211;

    // 0x140eee0fb: mov r8, qword ptr [rbp - 0xe8]
    r8 = v10119;

    // 0x140eee102: mov rax, r8
    rax = v14171;

    // 0x140eee105: mov r9, qword ptr [rbp - 0x18]
    r9 = v11778;

    // 0x140eee109: imul rax, r9
    rax = t411;

    // 0x140eee117: imul rcx, rax
    rcx = t412;

    // 0x140eee125: imul rdx, rax
    rdx = t413;

    // 0x140eee129: add rcx, r8
    rcx = t414;

    // 0x140eee12c: sub rdx, r8
    rdx = t415;

    // 0x140eee12f: mov r8, qword ptr [rbp - 0xc0]
    r8 = v12129;

    // 0x140eee136: add r8, rdx
    r8 = v14201;

    // 0x140eee139: mov rax, r8
    rax = v14211;

    // 0x140eee141: add rdx, qword ptr [rbp - 0x110]
    rdx = v14201;

    // 0x140eee148: add rcx, rax
    rcx = v14193;

    // 0x140eee14b: sub rdx, rax
    rdx = v14225;

    // 0x140eee14e: sub r8, rax
    r8 = v14211;

    // 0x140eee155: add rcx, rdi
    rcx = v14233;

    // 0x140eee158: sub r8, rdi
    r8 = v14249;

    // 0x140eee15b: sub rdx, rdi
    rdx = v14241;

    // 0x140eee162: add rcx, r8
    rcx = v14261;

    // 0x140eee165: sub rdx, r8
    rdx = v14277;

    // 0x140eee16c: add rdx, rcx
    rdx = v14289;

    // 0x140eee176: add r11, qword ptr [rbp - 0x30]
    r11 = v11614;

    // 0x140eee184: sub rax, r11
    rax = t416;

    // 0x140eee187: mov rdi, qword ptr [rbp - 0x20]
    rdi = v12559;

    // 0x140eee18f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12658;

    // 0x140eee193: sub rcx, r11
    rcx = t417;

    // 0x140eee196: sub rcx, rax
    rcx = v14354;

    // 0x140eee199: mov rdx, rcx
    rdx = v14362;

    // 0x140eee1a6: add rcx, rdx
    rcx = t418;

    // 0x140eee1a9: add rax, r11
    rax = v14328;

    // 0x140eee1ac: mov r11, qword ptr [rbp - 0x28]
    r11 = v12587;

    // 0x140eee1b4: add rax, rcx
    rax = v14382;

    // 0x140eee1c1: sub rcx, rax
    rcx = t419;

    // 0x140eee1c8: add rcx, rax
    rcx = v14396;

    // 0x140eee1d5: sub rax, rcx
    rax = t420;

    // 0x140eee1d8: add rcx, qword ptr [rbp - 0x80]
    rcx = t421;

    // 0x140eee1e6: add rdx, rcx
    rdx = t422;

    // 0x140eee1ed: add rdx, rax
    rdx = v14446;

    // 0x140eee201: imul rax, r9
    rax = t423;

    // 0x140eee205: mov r9, qword ptr [rbp - 0x58]
    r9 = v13776;

    // 0x140eee209: sub rsi, r9
    rsi = v13764;

    // 0x140eee216: add rcx, rsi
    rcx = t424;

    // 0x140eee21d: sub rsi, rcx
    rsi = v14485;

    // 0x140eee22a: add rdx, rsi
    rdx = t425;

    // 0x140eee231: sub rsi, rdx
    rsi = v14507;

    // 0x140eee23e: add rdi, rsi
    rdi = t426;

    // 0x140eee245: sub rsi, rdi
    rsi = v14529;

    // 0x140eee252: add rsi, r8
    rsi = t427;

    // 0x140eee259: add rax, qword ptr [rbp - 0x78]
    rax = t428;

    // 0x140eee25d: add rax, r13
    rax = v14573;

    // 0x140eee260: add rax, r9
    rax = v14581;

    // 0x140eee263: add rax, rcx
    rax = v14589;

    // 0x140eee266: add rax, rdx
    rax = v14597;

    // 0x140eee269: add rax, rdi
    rax = v14605;

    // 0x140eee26c: add rax, rsi
    rax = v14613;

    // 0x140eee279: add rcx, rax
    rcx = t429;

    // 0x140eee27c: add rcx, qword ptr [rbp - 0x38]
    rcx = t430;

    // 0x140eee280: mov r12, r15
    r12 = v14054;

    // 0x140eee28a: pop rbp
    rbp = v8173;

    // 0x14044b93b: mov rsp, r12
    rsp = v14647;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13461;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13592;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8182;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8188;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8179;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13923;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14046;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8185;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14092;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7973;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8173;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v14125;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8539;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14156;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14309;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v14731;

    // 0x1401b0888: mov rdi, rcx
    rdi = v14675;

    // 0x1401b0895: mov rdx, rcx
    rdx = v14675;

    // 0x1401b089c: mov rbx, rdx
    rbx = v14805;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v14805;

    // 0x1401b08ad: xor rbx, rdx
    rbx = v14827;

    // 0x1401b08b4: xor rbx, rdi
    rbx = v14841;

    // 0x1401b08cf: xor rcx, rdi
    rcx = v14858;

    // 0x1401b08d2: xor rcx, rax
    rcx = v14860;

    // 0x1401b08ed: xor r8, rax
    r8 = v14880;

    // 0x1401b08fa: imul rax, rbx
    rax = 0x0;

    // 0x1401b0905: sub r9, rax
    r9 = v14895;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t431;
    *(uint8_t*)0x7fff001fee4e = t432;
    *(uint8_t*)0x7fff001fee4d = t433;
    *(uint8_t*)0x7fff001fee4c = t434;
    *(uint8_t*)0x7fff001fee4b = t435;
    *(uint8_t*)0x7fff001fee4a = t436;
    *(uint8_t*)0x7fff001fee49 = t437;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t438;
    *(uint8_t*)0x7fff001fee76 = t439;
    *(uint8_t*)0x7fff001fee75 = t440;
    *(uint8_t*)0x7fff001fee74 = t441;
    *(uint8_t*)0x7fff001fee73 = t442;
    *(uint8_t*)0x7fff001fee72 = t443;
    *(uint8_t*)0x7fff001fee71 = t444;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t445;
    *(uint8_t*)0x7fff001fee96 = t446;
    *(uint8_t*)0x7fff001fee95 = t447;
    *(uint8_t*)0x7fff001fee94 = t448;
    *(uint8_t*)0x7fff001fee93 = t449;
    *(uint8_t*)0x7fff001fee92 = t450;
    *(uint8_t*)0x7fff001fee91 = t451;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t452;
    *(uint8_t*)0x7fff001feece = t453;
    *(uint8_t*)0x7fff001feecd = t454;
    *(uint8_t*)0x7fff001feecc = t455;
    *(uint8_t*)0x7fff001feecb = t456;
    *(uint8_t*)0x7fff001feeca = t457;
    *(uint8_t*)0x7fff001feec9 = t458;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t459;
    *(uint8_t*)0x7fff001fee26 = t460;
    *(uint8_t*)0x7fff001fee25 = t461;
    *(uint8_t*)0x7fff001fee24 = t462;
    *(uint8_t*)0x7fff001fee23 = t463;
    *(uint8_t*)0x7fff001fee22 = t464;
    *(uint8_t*)0x7fff001fee21 = t465;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t466;
    *(uint8_t*)0x7fff001fef2e = t467;
    *(uint8_t*)0x7fff001fef2d = t468;
    *(uint8_t*)0x7fff001fef2c = t469;
    *(uint8_t*)0x7fff001fef2b = t470;
    *(uint8_t*)0x7fff001fef2a = t471;
    *(uint8_t*)0x7fff001fef29 = t472;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t473;
    *(uint8_t*)0x7fff001fef3e = t474;
    *(uint8_t*)0x7fff001fef3d = t475;
    *(uint8_t*)0x7fff001fef3c = t476;
    *(uint8_t*)0x7fff001fef3b = t477;
    *(uint8_t*)0x7fff001fef3a = t478;
    *(uint8_t*)0x7fff001fef39 = t479;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t480;
    *(uint8_t*)0x7fff001fef46 = t481;
    *(uint8_t*)0x7fff001fef45 = t482;
    *(uint8_t*)0x7fff001fef44 = t483;
    *(uint8_t*)0x7fff001fef43 = t484;
    *(uint8_t*)0x7fff001fef42 = t485;
    *(uint8_t*)0x7fff001fef41 = t486;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t487;
    *(uint8_t*)0x7fff001fef66 = t488;
    *(uint8_t*)0x7fff001fef65 = t489;
    *(uint8_t*)0x7fff001fef64 = t490;
    *(uint8_t*)0x7fff001fef63 = t491;
    *(uint8_t*)0x7fff001fef62 = t492;
    *(uint8_t*)0x7fff001fef61 = t493;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t494;
    *(uint8_t*)0x7fff001fef96 = t495;
    *(uint8_t*)0x7fff001fef95 = t496;
    *(uint8_t*)0x7fff001fef94 = t497;
    *(uint8_t*)0x7fff001fef93 = t498;
    *(uint8_t*)0x7fff001fef92 = t499;
    *(uint8_t*)0x7fff001fef91 = t500;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t501;
    *(uint8_t*)0x7fff001fef9e = t502;
    *(uint8_t*)0x7fff001fef9d = t503;
    *(uint8_t*)0x7fff001fef9c = t504;
    *(uint8_t*)0x7fff001fef9b = t505;
    *(uint8_t*)0x7fff001fef9a = t506;
    *(uint8_t*)0x7fff001fef99 = t507;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t508;
    *(uint8_t*)0x7fff001fefb6 = t509;
    *(uint8_t*)0x7fff001fefb5 = t510;
    *(uint8_t*)0x7fff001fefb4 = t511;
    *(uint8_t*)0x7fff001fefb3 = t512;
    *(uint8_t*)0x7fff001fefb2 = t513;
    *(uint8_t*)0x7fff001fefb1 = t514;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403f4274: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14136a2c4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14136a2d5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c66f82: push rbp
    *(uint8_t*)0x7fff001fee37 = t487;
    *(uint8_t*)0x7fff001fee36 = t488;
    *(uint8_t*)0x7fff001fee35 = t489;
    *(uint8_t*)0x7fff001fee34 = t490;
    *(uint8_t*)0x7fff001fee33 = t491;
    *(uint8_t*)0x7fff001fee32 = t492;
    *(uint8_t*)0x7fff001fee31 = t493;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c66fb1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf5b365eba73f3fb9;

    // 0x140c66fb7: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2822;

    // 0x140c66fca: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf5b365eba73f3fba;

    // 0x140c66fd3: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2852;

    // 0x140c66fe9: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2871;

    // 0x140c66fed: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2867;

    // 0x140c67012: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x140c67016: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xdf1aa0ea70077885;

    // 0x140c6702a: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xdf1aa0ea70077886;

    // 0x140c67034: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2967;

    // 0x140c67045: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2984;

    // 0x140c6706d: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xc2b118a4e27e0115;

    // 0x140c67074: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3049;

    // 0x140c67084: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xc2b118a4e27e0116;

    // 0x140c6708a: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3079;

    // 0x140c6711f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3270;

    // 0x140c67137: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v3201;

    // 0x140c67160: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v3239;

    // 0x140c67177: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3379;

    // 0x140c671be: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3466;

    // 0x140c671ce: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3486;

    // 0x140c67259: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3503;

    // 0x140c67282: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v3594;

    // 0x140c672e9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x27f94543503ee19c;

    // 0x140c672fc: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v3821;

    // 0x140c6730c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3848;

    // 0x140c67342: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t515;
    *(uint8_t*)0x7fff001fed06 = t516;
    *(uint8_t*)0x7fff001fed05 = t517;
    *(uint8_t*)0x7fff001fed04 = t518;
    *(uint8_t*)0x7fff001fed03 = t519;
    *(uint8_t*)0x7fff001fed02 = t520;
    *(uint8_t*)0x7fff001fed01 = t521;
    *(uint64_t*)0x7fff001fed00 = v3905;

    // 0x140c67355: mov ecx, eax
    *(bytes<0>*)<sym> = t522;

    // 0x140c67357: and ecx, esi
    *(bytes<0>*)<sym> = t523;

    // 0x140c67359: lea edi, [rax + 0x20a]
    *(bytes<0>*)<sym> = t524;

    // 0x140c6735f: and edi, esi
    *(bytes<0>*)<sym> = t525;

    // 0x140c67368: mov ebx, r8d
    *(bytes<0>*)<sym> = t526;

    // 0x140c6736b: and ebx, esi
    *(bytes<0>*)<sym> = t527;

    // 0x140c6736d: cmp edi, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x140c6736f: adc r8d, 0
    *(bytes<0>*)<sym> = t529;

    // 0x140c6737d: and ecx, esi
    *(bytes<0>*)<sym> = t530;

    // 0x140c67382: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t531;
    *(uint8_t*)0x7fff001fede6 = t532;
    *(uint8_t*)0x7fff001fede5 = t533;
    *(uint8_t*)0x7fff001fede4 = t534;
    *(uint8_t*)0x7fff001fede3 = t535;
    *(uint8_t*)0x7fff001fede2 = t536;
    *(uint8_t*)0x7fff001fede1 = t537;
    *(uint64_t*)0x7fff001fede0 = v3920;

    // 0x140c6738a: mov r9d, r8d
    *(bytes<0>*)<sym> = t538;

    // 0x140c6738d: and r9d, esi
    *(bytes<0>*)<sym> = t539;

    // 0x140c67390: cmp ecx, ebx
    *(bytes<0>*)<sym> = t540;

    // 0x140c67392: adc r8d, 0
    *(bytes<0>*)<sym> = t541;

    // 0x140c673a3: and esi, r8d
    *(bytes<0>*)<sym> = t542;

    // 0x140c673b4: cmp r9d, esi
    *(bytes<0>*)<sym> = t543;

    // 0x140c673ba: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x140c673c4: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4116;

    // 0x140c673cf: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t544;
    *(uint8_t*)0x7fff001fed56 = t545;
    *(uint8_t*)0x7fff001fed55 = t546;
    *(uint8_t*)0x7fff001fed54 = t547;
    *(uint8_t*)0x7fff001fed53 = t548;
    *(uint8_t*)0x7fff001fed52 = t549;
    *(uint8_t*)0x7fff001fed51 = t550;
    *(uint64_t*)0x7fff001fed50 = v4129;

    // 0x140c673da: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t551;
    *(uint8_t*)0x7fff001fed3e = t552;
    *(uint8_t*)0x7fff001fed3d = t553;
    *(uint8_t*)0x7fff001fed3c = t554;
    *(uint8_t*)0x7fff001fed3b = t555;
    *(uint8_t*)0x7fff001fed3a = t556;
    *(uint8_t*)0x7fff001fed39 = t557;
    *(uint64_t*)0x7fff001fed38 = v4142;

    // 0x140c673ec: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t558;
    *(uint8_t*)0x7fff001fedde = t559;
    *(uint8_t*)0x7fff001feddd = t560;
    *(uint8_t*)0x7fff001feddc = t561;
    *(uint8_t*)0x7fff001feddb = t562;
    *(uint8_t*)0x7fff001fedda = t563;
    *(uint8_t*)0x7fff001fedd9 = t564;
    *(uint64_t*)0x7fff001fedd8 = v4157;

    // 0x140c673f7: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v4170;

    // 0x140c67405: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t565;
    *(uint8_t*)0x7fff001fed36 = t566;
    *(uint8_t*)0x7fff001fed35 = t567;
    *(uint8_t*)0x7fff001fed34 = t568;
    *(uint8_t*)0x7fff001fed33 = t569;
    *(uint8_t*)0x7fff001fed32 = t570;
    *(uint8_t*)0x7fff001fed31 = t571;
    *(uint64_t*)0x7fff001fed30 = v4183;

    // 0x140c67413: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t572;
    *(uint8_t*)0x7fff001fed2e = t573;
    *(uint8_t*)0x7fff001fed2d = t574;
    *(uint8_t*)0x7fff001fed2c = t575;
    *(uint8_t*)0x7fff001fed2b = t576;
    *(uint8_t*)0x7fff001fed2a = t577;
    *(uint8_t*)0x7fff001fed29 = t578;
    *(uint64_t*)0x7fff001fed28 = v4196;

    // 0x140c67421: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t579;
    *(uint8_t*)0x7fff001fee16 = t580;
    *(uint8_t*)0x7fff001fee15 = t581;
    *(uint8_t*)0x7fff001fee14 = t582;
    *(uint8_t*)0x7fff001fee13 = t583;
    *(uint8_t*)0x7fff001fee12 = t584;
    *(uint8_t*)0x7fff001fee11 = t585;
    *(uint64_t*)0x7fff001fee10 = v4209;

    // 0x140c6742c: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4222;

    // 0x140c6743a: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t586;
    *(uint8_t*)0x7fff001fed26 = t587;
    *(uint8_t*)0x7fff001fed25 = t588;
    *(uint8_t*)0x7fff001fed24 = t589;
    *(uint8_t*)0x7fff001fed23 = t590;
    *(uint8_t*)0x7fff001fed22 = t591;
    *(uint8_t*)0x7fff001fed21 = t592;
    *(uint64_t*)0x7fff001fed20 = v4235;

    // 0x140c67452: movzx eax, bl
    *(bytes<0>*)<sym> = t593;
    *(bytes<0>*)<sym> = t594;

    // 0x140c674ac: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t595;
    *(uint8_t*)0x7fff001fedc6 = t596;
    *(uint8_t*)0x7fff001fedc5 = t597;
    *(uint8_t*)0x7fff001fedc4 = t598;
    *(uint8_t*)0x7fff001fedc3 = t599;
    *(uint8_t*)0x7fff001fedc2 = t600;
    *(uint8_t*)0x7fff001fedc1 = t601;
    *(uint64_t*)0x7fff001fedc0 = v4356;

    // 0x140c674ba: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4383;

    // 0x140c674d8: cmp dx, cx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140c674e6: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v4250;

    // 0x140c674f3: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c67540: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v4590;

    // 0x140c67685: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v4950;

    // 0x140c6770b: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v5040;

    // 0x140c6779d: cmp r12, rax
    *(bytes<0>*)<sym> = 0xbc649bc3da1ac44a;

    // 0x140c677d2: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v5342;

    // 0x140c67814: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5428;

    // 0x140c6783e: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5483;

    // 0x140c67883: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5570;

    // 0x140c678b7: mov dword ptr [r11 + rcx], esi
    *(uint8_t*)0x20d = 0x0;
    *(uint8_t*)0x20c = 0x0;
    *(uint8_t*)0x20b = 0x0;
    *(uint8_t*)0x20a = 0x0;
    *(uint32_t*)0x20a = 0x0;

    // 0x140c67904: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5699;

    // 0x140c67942: mov qword ptr [rcx + r8], r9
    *(uint64_t*)0x7fff001ff008 = v5756;

    // 0x140c67953: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t602;
    *(uint8_t*)0x7fff001fedc6 = t603;
    *(uint8_t*)0x7fff001fedc5 = t604;
    *(uint8_t*)0x7fff001fedc4 = t605;
    *(uint8_t*)0x7fff001fedc3 = t606;
    *(uint8_t*)0x7fff001fedc2 = t607;
    *(uint8_t*)0x7fff001fedc1 = t608;
    *(uint64_t*)0x7fff001fedc0 = v5787;

    // 0x140c67974: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5769;

    // 0x140c679a6: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5888;

    // 0x140c679f2: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v5976;

    // 0x140c67a46: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v6073;

    // 0x140c67aaf: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x83;
    *(uint8_t*)0x7fff001fedae = 0x1c;
    *(uint8_t*)0x7fff001fedad = 0xc3;
    *(uint8_t*)0x7fff001fedac = 0xa0;
    *(uint64_t*)0x7fff001feda8 = v6197;

    // 0x140c67b0a: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v5918;

    // 0x140c67b17: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6339;

    // 0x140c67b53: cmp rdx, rcx
    *(bytes<0>*)<sym> = t609;

    // 0x140c67b5d: mov qword ptr [r12], r8
    *(uint64_t*)0x7fff001fee40 = v6205;

    // 0x140c67b61: adc eax, 0
    *(bytes<0>*)<sym> = t610;

    // 0x140c67b64: mov qword ptr [r12 + 8], rdi
    *(uint64_t*)0x7fff001fee48 = v6389;

    // 0x140c67b8f: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v6141;

    // 0x140c67bb1: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t611;
    *(uint8_t*)0x7fff001fee76 = t612;
    *(uint8_t*)0x7fff001fee75 = t613;
    *(uint8_t*)0x7fff001fee74 = t614;
    *(uint8_t*)0x7fff001fee73 = t615;
    *(uint8_t*)0x7fff001fee72 = t616;
    *(uint8_t*)0x7fff001fee71 = t617;
    *(uint64_t*)0x7fff001fee70 = v6538;

    // 0x140c67c05: mov qword ptr [r12 + 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v6620;

    // 0x140c67c87: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t618;
    *(uint8_t*)0x7fff001fef2e = t619;
    *(uint8_t*)0x7fff001fef2d = t620;
    *(uint8_t*)0x7fff001fef2c = t621;
    *(uint8_t*)0x7fff001fef2b = t622;
    *(uint8_t*)0x7fff001fef2a = t623;
    *(uint8_t*)0x7fff001fef29 = t624;
    *(uint64_t*)0x7fff001fef28 = v6749;

    // 0x140c67cff: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t625;
    *(uint8_t*)0x7fff001fedfe = t626;
    *(uint8_t*)0x7fff001fedfd = t627;
    *(uint8_t*)0x7fff001fedfc = t628;
    *(uint8_t*)0x7fff001fedfb = t629;
    *(uint8_t*)0x7fff001fedfa = t630;
    *(uint8_t*)0x7fff001fedf9 = t631;
    *(uint64_t*)0x7fff001fedf8 = v6843;

    // 0x140c67d06: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t632;
    *(uint8_t*)0x7fff001fede6 = t633;
    *(uint8_t*)0x7fff001fede5 = t634;
    *(uint8_t*)0x7fff001fede4 = t635;
    *(uint8_t*)0x7fff001fede3 = t636;
    *(uint8_t*)0x7fff001fede2 = t637;
    *(uint8_t*)0x7fff001fede1 = t638;
    *(uint64_t*)0x7fff001fede0 = v6862;

    // 0x140c67d36: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6907;

    // 0x140c67d49: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6940;

    // 0x140c67d6c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6971;

    // 0x140c67def: mov qword ptr [r13 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v7185;

    // 0x140c67dfa: mov qword ptr [r13 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t639;
    *(uint8_t*)0x7fff001fef3e = t640;
    *(uint8_t*)0x7fff001fef3d = t641;
    *(uint8_t*)0x7fff001fef3c = t642;
    *(uint8_t*)0x7fff001fef3b = t643;
    *(uint8_t*)0x7fff001fef3a = t644;
    *(uint8_t*)0x7fff001fef39 = t645;
    *(uint64_t*)0x7fff001fef38 = v7206;

    // 0x140c67e49: mov qword ptr [r13 + 0x108], rdx
    *(uint64_t*)0x7fff001fef48 = v7267;

    // 0x140c67e65: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v7313;

    // 0x140c67f76: mov qword ptr [r10 + 0x128], r12
    *(uint64_t*)0x7fff001fef68 = v7576;

    // 0x140c67f81: mov qword ptr [r10 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t646;
    *(uint8_t*)0x7fff001fef96 = t647;
    *(uint8_t*)0x7fff001fef95 = t648;
    *(uint8_t*)0x7fff001fef94 = t649;
    *(uint8_t*)0x7fff001fef93 = t650;
    *(uint8_t*)0x7fff001fef92 = t651;
    *(uint8_t*)0x7fff001fef91 = t652;
    *(uint64_t*)0x7fff001fef90 = v7597;

    // 0x140c67f8f: mov qword ptr [r10 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t653;
    *(uint8_t*)0x7fff001fef9e = t654;
    *(uint8_t*)0x7fff001fef9d = t655;
    *(uint8_t*)0x7fff001fef9c = t656;
    *(uint8_t*)0x7fff001fef9b = t657;
    *(uint8_t*)0x7fff001fef9a = t658;
    *(uint8_t*)0x7fff001fef99 = t659;
    *(uint64_t*)0x7fff001fef98 = v7610;

    // 0x140c67fc4: mov qword ptr [r12 + 0x170], r11
    *(uint64_t*)0x7fff001fefb0 = v7693;

    // 0x140c6800a: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t660;
    *(uint8_t*)0x7fff001fefde = t661;
    *(uint8_t*)0x7fff001fefdd = t662;
    *(uint8_t*)0x7fff001fefdc = t663;
    *(uint8_t*)0x7fff001fefdb = t664;
    *(uint8_t*)0x7fff001fefda = t665;
    *(uint8_t*)0x7fff001fefd9 = t666;
    *(uint64_t*)0x7fff001fefd8 = v7788;

    // 0x1401e3388: push r15
    *(uint8_t*)0x7fff001feff7 = t667;
    *(uint8_t*)0x7fff001feff6 = t668;
    *(uint8_t*)0x7fff001feff5 = t669;
    *(uint8_t*)0x7fff001feff4 = t670;
    *(uint8_t*)0x7fff001feff3 = t671;
    *(uint8_t*)0x7fff001feff2 = t672;
    *(uint8_t*)0x7fff001feff1 = t673;
    *(uint64_t*)0x7fff001feff0 = v7971;

    // 0x1401e338a: push r14
    *(uint8_t*)0x7fff001fefef = t674;
    *(uint8_t*)0x7fff001fefee = t675;
    *(uint8_t*)0x7fff001fefed = t676;
    *(uint8_t*)0x7fff001fefec = t677;
    *(uint8_t*)0x7fff001fefeb = t678;
    *(uint8_t*)0x7fff001fefea = t679;
    *(uint8_t*)0x7fff001fefe9 = t680;
    *(uint64_t*)0x7fff001fefe8 = v7947;

    // 0x1401e338c: push r13
    *(uint8_t*)0x7fff001fefe7 = t681;
    *(uint8_t*)0x7fff001fefe6 = t682;
    *(uint8_t*)0x7fff001fefe5 = t683;
    *(uint8_t*)0x7fff001fefe4 = t684;
    *(uint8_t*)0x7fff001fefe3 = t685;
    *(uint8_t*)0x7fff001fefe2 = t686;
    *(uint8_t*)0x7fff001fefe1 = t687;
    *(uint64_t*)0x7fff001fefe0 = v7969;

    // 0x1401e338e: push r12
    *(uint64_t*)0x7fff001fefd8 = v7945;

    // 0x1401e3390: push rsi
    *(uint8_t*)0x7fff001fefd7 = t688;
    *(uint8_t*)0x7fff001fefd6 = t689;
    *(uint8_t*)0x7fff001fefd5 = t690;
    *(uint8_t*)0x7fff001fefd4 = t691;
    *(uint8_t*)0x7fff001fefd3 = t692;
    *(uint8_t*)0x7fff001fefd2 = t693;
    *(uint8_t*)0x7fff001fefd1 = t694;
    *(uint64_t*)0x7fff001fefd0 = v7955;

    // 0x1401e3391: push rdi
    *(uint8_t*)0x7fff001fefcf = t695;
    *(uint8_t*)0x7fff001fefce = t696;
    *(uint8_t*)0x7fff001fefcd = t697;
    *(uint8_t*)0x7fff001fefcc = t698;
    *(uint8_t*)0x7fff001fefcb = t699;
    *(uint8_t*)0x7fff001fefca = t700;
    *(uint8_t*)0x7fff001fefc9 = t701;
    *(uint64_t*)0x7fff001fefc8 = v7987;

    // 0x1401e3392: push rbp
    *(uint8_t*)0x7fff001fefc7 = t702;
    *(uint8_t*)0x7fff001fefc6 = t703;
    *(uint8_t*)0x7fff001fefc5 = t704;
    *(uint8_t*)0x7fff001fefc4 = t705;
    *(uint8_t*)0x7fff001fefc3 = t706;
    *(uint8_t*)0x7fff001fefc2 = t707;
    *(uint8_t*)0x7fff001fefc1 = t708;
    *(uint64_t*)0x7fff001fefc0 = v7977;

    // 0x1401e3393: push rbx
    *(uint8_t*)0x7fff001fefbf = t709;
    *(uint8_t*)0x7fff001fefbe = t710;
    *(uint8_t*)0x7fff001fefbd = t711;
    *(uint8_t*)0x7fff001fefbc = t712;
    *(uint8_t*)0x7fff001fefbb = t713;
    *(uint8_t*)0x7fff001fefba = t714;
    *(uint8_t*)0x7fff001fefb9 = t715;
    *(uint64_t*)0x7fff001fefb8 = v7985;

    // 0x1401e33c1: test rbp, rbp
    *(bytes<0>*)<sym> = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v8152;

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
    *(uint8_t*)0x7fff001fee77 = t716;
    *(uint8_t*)0x7fff001fee76 = t717;
    *(uint8_t*)0x7fff001fee75 = t718;
    *(uint8_t*)0x7fff001fee74 = t719;
    *(uint8_t*)0x7fff001fee73 = t720;
    *(uint8_t*)0x7fff001fee72 = t721;
    *(uint8_t*)0x7fff001fee71 = t722;
    *(uint64_t*)0x7fff001fee70 = v7941;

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
    *(uint64_t*)0x7fff001fee88 = v8182;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t723;
    *(uint8_t*)0x7fff001fee96 = t724;
    *(uint8_t*)0x7fff001fee95 = t725;
    *(uint8_t*)0x7fff001fee94 = t726;
    *(uint8_t*)0x7fff001fee93 = t727;
    *(uint8_t*)0x7fff001fee92 = t728;
    *(uint8_t*)0x7fff001fee91 = t729;
    *(uint64_t*)0x7fff001fee90 = v8188;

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
    *(uint8_t*)0x7fff001feecf = t730;
    *(uint8_t*)0x7fff001feece = t731;
    *(uint8_t*)0x7fff001feecd = t732;
    *(uint8_t*)0x7fff001feecc = t733;
    *(uint8_t*)0x7fff001feecb = t734;
    *(uint8_t*)0x7fff001feeca = t735;
    *(uint8_t*)0x7fff001feec9 = t736;
    *(uint64_t*)0x7fff001feec8 = v8179;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8119;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v8403;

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
    *(uint64_t*)0x7fff001fee30 = v8417;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8451;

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
    *(uint64_t*)0x7fff001fee28 = v8464;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t737;
    *(uint8_t*)0x7fff001fee26 = t738;
    *(uint8_t*)0x7fff001fee25 = t739;
    *(uint8_t*)0x7fff001fee24 = t740;
    *(uint8_t*)0x7fff001fee23 = t741;
    *(uint8_t*)0x7fff001fee22 = t742;
    *(uint8_t*)0x7fff001fee21 = t743;
    *(uint64_t*)0x7fff001fee20 = v8170;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v8526;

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
    *(uint64_t*)0x7fff001fef28 = v8145;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v8542;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t744;
    *(uint8_t*)0x7fff001fef3e = t745;
    *(uint8_t*)0x7fff001fef3d = t746;
    *(uint8_t*)0x7fff001fef3c = t747;
    *(uint8_t*)0x7fff001fef3b = t748;
    *(uint8_t*)0x7fff001fef3a = t749;
    *(uint8_t*)0x7fff001fef39 = t750;
    *(uint64_t*)0x7fff001fef38 = v8185;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t751;
    *(uint8_t*)0x7fff001fef46 = t752;
    *(uint8_t*)0x7fff001fef45 = t753;
    *(uint8_t*)0x7fff001fef44 = t754;
    *(uint8_t*)0x7fff001fef43 = t755;
    *(uint8_t*)0x7fff001fef42 = t756;
    *(uint8_t*)0x7fff001fef41 = t757;
    *(uint64_t*)0x7fff001fef40 = v8191;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7973;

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
    *(uint8_t*)0x7fff001fef67 = t758;
    *(uint8_t*)0x7fff001fef66 = t759;
    *(uint8_t*)0x7fff001fef65 = t760;
    *(uint8_t*)0x7fff001fef64 = t761;
    *(uint8_t*)0x7fff001fef63 = t762;
    *(uint8_t*)0x7fff001fef62 = t763;
    *(uint8_t*)0x7fff001fef61 = t764;
    *(uint64_t*)0x7fff001fef60 = v8173;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v8123;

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
    *(uint8_t*)0x7fff001fef97 = t765;
    *(uint8_t*)0x7fff001fef96 = t766;
    *(uint8_t*)0x7fff001fef95 = t767;
    *(uint8_t*)0x7fff001fef94 = t768;
    *(uint8_t*)0x7fff001fef93 = t769;
    *(uint8_t*)0x7fff001fef92 = t770;
    *(uint8_t*)0x7fff001fef91 = t771;
    *(uint64_t*)0x7fff001fef90 = v8539;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t772;
    *(uint8_t*)0x7fff001fef9e = t773;
    *(uint8_t*)0x7fff001fef9d = t774;
    *(uint8_t*)0x7fff001fef9c = t775;
    *(uint8_t*)0x7fff001fef9b = t776;
    *(uint8_t*)0x7fff001fef9a = t777;
    *(uint8_t*)0x7fff001fef99 = t778;
    *(uint64_t*)0x7fff001fef98 = v8176;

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
    *(uint64_t*)0x7fff001fefb0 = v7991;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403c7005: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8813;

    // 0x14229428d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8846;

    // 0x14229429e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8867;

    // 0x140eed0a8: push rbp
    *(uint8_t*)0x7fff001fee37 = t758;
    *(uint8_t*)0x7fff001fee36 = t759;
    *(uint8_t*)0x7fff001fee35 = t760;
    *(uint8_t*)0x7fff001fee34 = t761;
    *(uint8_t*)0x7fff001fee33 = t762;
    *(uint8_t*)0x7fff001fee32 = t763;
    *(uint8_t*)0x7fff001fee31 = t764;
    *(uint64_t*)0x7fff001fee30 = v8173;

    // 0x140eed0b7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x5a;
    *(uint8_t*)0x7fff001fedb6 = 0xe;
    *(uint8_t*)0x7fff001fedb5 = 0x51;
    *(uint8_t*)0x7fff001fedb4 = 0x7a;
    *(uint8_t*)0x7fff001fedb3 = 0x79;
    *(uint8_t*)0x7fff001fedb2 = 0xb0;
    *(uint8_t*)0x7fff001fedb1 = 0x8d;
    *(uint64_t*)0x7fff001fedb0 = v8928;

    // 0x140eed0c0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8941;

    // 0x140eed0cc: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t779;
    *(uint8_t*)0x7fff001fedde = t780;
    *(uint8_t*)0x7fff001feddd = t781;
    *(uint8_t*)0x7fff001feddc = t782;
    *(uint8_t*)0x7fff001feddb = t783;
    *(uint8_t*)0x7fff001fedda = t784;
    *(uint8_t*)0x7fff001fedd9 = t785;
    *(uint64_t*)0x7fff001fedd8 = v8954;

    // 0x140eed0d5: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8967;

    // 0x140eed0de: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t786;
    *(uint8_t*)0x7fff001fede6 = t787;
    *(uint8_t*)0x7fff001fede5 = t788;
    *(uint8_t*)0x7fff001fede4 = t789;
    *(uint8_t*)0x7fff001fede3 = t790;
    *(uint8_t*)0x7fff001fede2 = t791;
    *(uint8_t*)0x7fff001fede1 = t792;
    *(uint64_t*)0x7fff001fede0 = v8980;

    // 0x140eed0ea: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v8993;

    // 0x140eed102: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1b04cfca3c6a2c52;

    // 0x140eed10b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9025;

    // 0x140eed126: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v9051;

    // 0x140eed14a: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v9006;

    // 0x140eed156: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t793;
    *(uint8_t*)0x7fff001fedf6 = t794;
    *(uint8_t*)0x7fff001fedf5 = t795;
    *(uint8_t*)0x7fff001fedf4 = t796;
    *(uint8_t*)0x7fff001fedf3 = t797;
    *(uint8_t*)0x7fff001fedf2 = t798;
    *(uint8_t*)0x7fff001fedf1 = t799;
    *(uint64_t*)0x7fff001fedf0 = v9110;

    // 0x140eed166: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t800;
    *(uint8_t*)0x7fff001fed66 = t801;
    *(uint8_t*)0x7fff001fed65 = t802;
    *(uint8_t*)0x7fff001fed64 = t803;
    *(uint8_t*)0x7fff001fed63 = t804;
    *(uint8_t*)0x7fff001fed62 = t805;
    *(uint8_t*)0x7fff001fed61 = t806;
    *(uint64_t*)0x7fff001fed60 = v9133;

    // 0x140eed175: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v9146;

    // 0x140eed181: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9159;

    // 0x140eed18d: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0x51;
    *(uint8_t*)0x7fff001fed45 = 0xaf;
    *(uint8_t*)0x7fff001fed44 = 0xd7;
    *(uint8_t*)0x7fff001fed43 = 0xed;
    *(uint8_t*)0x7fff001fed42 = 0x55;
    *(uint8_t*)0x7fff001fed41 = 0x8c;
    *(uint64_t*)0x7fff001fed40 = v9172;

    // 0x140eed19c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t807;
    *(uint8_t*)0x7fff001fed3e = t808;
    *(uint8_t*)0x7fff001fed3d = t809;
    *(uint8_t*)0x7fff001fed3c = t810;
    *(uint8_t*)0x7fff001fed3b = t811;
    *(uint8_t*)0x7fff001fed3a = t812;
    *(uint8_t*)0x7fff001fed39 = t813;
    *(uint64_t*)0x7fff001fed38 = v9185;

    // 0x140eed1ab: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9198;

    // 0x140eed1ba: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t814;
    *(uint8_t*)0x7fff001fed2e = t815;
    *(uint8_t*)0x7fff001fed2d = t816;
    *(uint8_t*)0x7fff001fed2c = t817;
    *(uint8_t*)0x7fff001fed2b = t818;
    *(uint8_t*)0x7fff001fed2a = t819;
    *(uint8_t*)0x7fff001fed29 = t820;
    *(uint64_t*)0x7fff001fed28 = v9211;

    // 0x140eed1c9: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9224;

    // 0x140eed264: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x31b0000;

    // 0x140eed270: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x47c000;

    // 0x140eed27d: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x2ae31;

    // 0x140eed2af: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9530;

    // 0x140eed30a: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x80a814b;

    // 0x140eed32e: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x719e2ff;

    // 0x140eed334: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x18e61d01;

    // 0x140eed377: cmp r8b, 0x1f
    *(bytes<0>*)<sym> = 0xe6;

    // 0x140eed37e: cmp r8b, al
    *(bytes<0>*)<sym> = 0xff;

    // 0x140eed3a6: cmp ecx, 0x18
    *(bytes<0>*)<sym> = 0x400;

    // 0x140eed3c0: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x180000;

    // 0x140eed3f3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf985ced6b4295257;

    // 0x140eed3f9: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10006;

    // 0x140eed40c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf985ced6b4295258;

    // 0x140eed43c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v10036;

    // 0x140eed455: mov ecx, dword ptr [rdx + rcx]
    *(bytes<0>*)<sym> = t821;

    // 0x140eed458: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t822;
    *(uint8_t*)0x7fff001fed4e = t823;
    *(uint8_t*)0x7fff001fed4d = t824;
    *(uint8_t*)0x7fff001fed4c = t825;
    *(uint8_t*)0x7fff001fed4b = v1079;
    *(uint8_t*)0x7fff001fed4a = v1077;
    *(uint8_t*)0x7fff001fed49 = v1075;
    *(uint64_t*)0x7fff001fed48 = v10119;

    // 0x140eed463: lea eax, [rcx + 1]
    *(bytes<0>*)<sym> = t826;

    // 0x140eed46b: and eax, edx
    *(bytes<0>*)<sym> = t827;

    // 0x140eed473: shr esi, 0x14
    *(bytes<0>*)<sym> = t828;

    // 0x140eed476: cmp eax, 1
    *(bytes<0>*)<sym> = t829;

    // 0x140eed47d: mov ecx, esi
    *(bytes<0>*)<sym> = t830;

    // 0x140eed47f: shl ecx, 0x14
    *(bytes<0>*)<sym> = t831;

    // 0x140eed482: or ecx, eax
    *(bytes<0>*)<sym> = t832;

    // 0x140eed4bf: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x56cd397d88f285dd;

    // 0x140eed4c6: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v10259;

    // 0x140eed4d7: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x56cd397d88f285de;

    // 0x140eed4de: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v10289;

    // 0x140eed50f: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v8809;

    // 0x140eed541: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t833;
    *(uint8_t*)0x7fff001fedee = t834;
    *(uint8_t*)0x7fff001feded = t835;
    *(uint8_t*)0x7fff001fedec = t836;
    *(uint8_t*)0x7fff001fedeb = t837;
    *(uint8_t*)0x7fff001fedea = t838;
    *(uint8_t*)0x7fff001fede9 = t839;
    *(uint64_t*)0x7fff001fede8 = v10195;

    // 0x140eed545: neg ecx
    *(bytes<0>*)<sym> = t840;

    // 0x140eed547: and ecx, r14d
    *(bytes<0>*)<sym> = t841;

    // 0x140eed54d: sub edi, eax
    *(bytes<0>*)<sym> = t840;

    // 0x140eed54f: and edi, r14d
    *(bytes<0>*)<sym> = t842;

    // 0x140eed554: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eed563: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eed56f: shr esi, 9
    *(bytes<0>*)<sym> = t843;

    // 0x140eed572: and esi, 7
    *(bytes<0>*)<sym> = t844;

    // 0x140eed577: test ecx, ecx
    *(bytes<0>*)<sym> = v10424;

    // 0x140eed57c: sub r13d, esi
    *(bytes<0>*)<sym> = t845;

    // 0x140eed57f: sub r13d, eax
    *(bytes<0>*)<sym> = t846;

    // 0x140eed585: and ecx, r14d
    *(bytes<0>*)<sym> = t847;

    // 0x140eed588: add esi, eax
    *(bytes<0>*)<sym> = t848;

    // 0x140eed58a: neg esi
    *(bytes<0>*)<sym> = t849;

    // 0x140eed58c: and r14d, esi
    *(bytes<0>*)<sym> = t850;

    // 0x140eed58f: cmp r14d, ecx
    *(bytes<0>*)<sym> = t851;

    // 0x140eed59c: test esi, esi
    *(bytes<0>*)<sym> = v10570;

    // 0x140eed5bf: movzx eax, r14b
    *(bytes<0>*)<sym> = t852;
    *(bytes<0>*)<sym> = t853;

    // 0x140eed6d0: mov dword ptr [rbx + r13], eax
    *(uint8_t*)0x7fff001fedab = t837;
    *(uint8_t*)0x7fff001fedaa = t838;
    *(uint8_t*)0x7fff001feda9 = t839;
    *(uint32_t*)0x7fff001feda8 = v10194;

    // 0x140eed6ff: movzx eax, cl
    *(bytes<0>*)<sym> = t854;
    *(bytes<0>*)<sym> = t855;

    // 0x140eed702: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t856;
    *(uint8_t*)0x7fff001fed96 = t857;
    *(uint8_t*)0x7fff001fed95 = t858;
    *(uint8_t*)0x7fff001fed94 = t859;
    *(uint8_t*)0x7fff001fed93 = t860;
    *(uint8_t*)0x7fff001fed92 = t861;
    *(uint8_t*)0x7fff001fed91 = t862;
    *(uint64_t*)0x7fff001fed90 = v11071;

    // 0x140eed80f: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t863;
    *(uint8_t*)0x7fff001fed86 = t864;
    *(uint8_t*)0x7fff001fed85 = t865;
    *(uint8_t*)0x7fff001fed84 = t866;
    *(uint8_t*)0x7fff001fed83 = t867;
    *(uint8_t*)0x7fff001fed82 = t868;
    *(uint8_t*)0x7fff001fed81 = t869;
    *(uint64_t*)0x7fff001fed80 = v11371;

    // 0x140eed8d3: mov dword ptr [rbp - 0x5c], ebx
    *(uint8_t*)0x7fff001fedd7 = 0xaa;
    *(uint8_t*)0x7fff001fedd6 = 0xd3;
    *(uint8_t*)0x7fff001fedd5 = 0xec;
    *(uint8_t*)0x7fff001fedd4 = 0x74;
    *(uint32_t*)0x7fff001fedd4 = 0xaad3ec74;

    // 0x140eed8dc: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t870;
    *(uint8_t*)0x7fff001fee06 = t871;
    *(uint8_t*)0x7fff001fee05 = t872;
    *(uint8_t*)0x7fff001fee04 = t873;
    *(uint8_t*)0x7fff001fee03 = t874;
    *(uint8_t*)0x7fff001fee02 = t875;
    *(uint8_t*)0x7fff001fee01 = t876;
    *(uint64_t*)0x7fff001fee00 = v11614;

    // 0x140eed930: cmp r9, rcx
    *(bytes<0>*)<sym> = t877;

    // 0x140eed95f: and r9d, ebx
    *(bytes<0>*)<sym> = t878;

    // 0x140eed962: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t879;
    *(uint8_t*)0x7fff001fee1e = t880;
    *(uint8_t*)0x7fff001fee1d = t881;
    *(uint8_t*)0x7fff001fee1c = t882;
    *(uint8_t*)0x7fff001fee1b = t883;
    *(uint8_t*)0x7fff001fee1a = t884;
    *(uint8_t*)0x7fff001fee19 = t885;
    *(uint64_t*)0x7fff001fee18 = v11778;

    // 0x140eed9a3: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11864;

    // 0x140eed9cd: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11919;

    // 0x140eeda15: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12006;

    // 0x140eeda5f: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12093;

    // 0x140eedab2: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v11284;

    // 0x140eedabc: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12190;

    // 0x140eedacd: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t886;
    *(uint8_t*)0x7fff001fed6e = t887;
    *(uint8_t*)0x7fff001fed6d = t888;
    *(uint8_t*)0x7fff001fed6c = t889;
    *(uint8_t*)0x7fff001fed6b = t890;
    *(uint8_t*)0x7fff001fed6a = t891;
    *(uint8_t*)0x7fff001fed69 = t892;
    *(uint64_t*)0x7fff001fed68 = v12219;

    // 0x140eedbf4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12559;

    // 0x140eedc0c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12587;

    // 0x140eedc3f: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t893;
    *(uint8_t*)0x7fff001fede6 = t894;
    *(uint8_t*)0x7fff001fede5 = t895;
    *(uint8_t*)0x7fff001fede4 = t896;
    *(uint8_t*)0x7fff001fede3 = t897;
    *(uint8_t*)0x7fff001fede2 = t898;
    *(uint8_t*)0x7fff001fede1 = t899;
    *(uint64_t*)0x7fff001fede0 = v12658;

    // 0x140eedcad: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12804;

    // 0x140eedce0: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12129;

    // 0x140eedced: mov esi, r8d
    *(bytes<0>*)<sym> = t900;

    // 0x140eedcf5: and esi, edx
    *(bytes<0>*)<sym> = t901;

    // 0x140eedcfc: mov ecx, r8d
    *(bytes<0>*)<sym> = t900;

    // 0x140eedcff: and ecx, eax
    *(bytes<0>*)<sym> = t902;

    // 0x140eedd01: add ecx, ecx
    *(bytes<0>*)<sym> = t903;

    // 0x140eedd03: add eax, r8d
    *(bytes<0>*)<sym> = t904;

    // 0x140eedd06: and eax, edx
    *(bytes<0>*)<sym> = t905;

    // 0x140eedd08: neg ecx
    *(bytes<0>*)<sym> = t906;

    // 0x140eedd0a: lea edi, [r8 + rcx]
    *(bytes<0>*)<sym> = t907;

    // 0x140eedd0e: add edi, 0x38e596
    *(bytes<0>*)<sym> = t908;

    // 0x140eedd14: and edi, edx
    *(bytes<0>*)<sym> = t909;

    // 0x140eedd1d: mov r9d, r13d
    *(bytes<0>*)<sym> = t910;

    // 0x140eedd20: and r9d, edx
    *(bytes<0>*)<sym> = t911;

    // 0x140eedd2a: and ecx, 0x710dce
    *(bytes<0>*)<sym> = t912;

    // 0x140eedd32: cmp edi, eax
    *(bytes<0>*)<sym> = t913;

    // 0x140eedd37: cmp eax, esi
    *(bytes<0>*)<sym> = t914;

    // 0x140eedd39: adc r13d, 0x3886e7
    *(bytes<0>*)<sym> = t915;

    // 0x140eedd43: sub eax, ecx
    *(bytes<0>*)<sym> = t916;

    // 0x140eedd45: sub eax, ebx
    *(bytes<0>*)<sym> = t917;

    // 0x140eedd50: and esi, edx
    *(bytes<0>*)<sym> = t918;

    // 0x140eedd52: and r13d, edx
    *(bytes<0>*)<sym> = t919;

    // 0x140eedd60: and r8d, 0x850
    *(bytes<0>*)<sym> = t920;

    // 0x140eedd69: cmp esi, r13d
    *(bytes<0>*)<sym> = t921;

    // 0x140eedd71: or ecx, ebx
    *(bytes<0>*)<sym> = t922;

    // 0x140eedd77: and esi, ebx
    *(bytes<0>*)<sym> = t923;

    // 0x140eedd79: or esi, edx
    *(bytes<0>*)<sym> = t924;

    // 0x140eedd7b: or esi, r8d
    *(bytes<0>*)<sym> = t925;

    // 0x140eedd7e: cmp r13d, r9d
    *(bytes<0>*)<sym> = t926;

    // 0x140eedd99: mov word ptr [rcx + rdx], bx
    *(uint8_t*)0x7fff001feda9 = 0xec;
    *(uint16_t*)0x7fff001feda8 = 0xec74;

    // 0x140eedd9d: sub eax, esi
    *(bytes<0>*)<sym> = t927;

    // 0x140eeddac: add eax, 0xc28
    *(bytes<0>*)<sym> = t928;

    // 0x140eede74: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t929;
    *(uint8_t*)0x7fff001fedfe = t930;
    *(uint8_t*)0x7fff001fedfd = t931;
    *(uint8_t*)0x7fff001fedfc = t932;
    *(uint8_t*)0x7fff001fedfb = t933;
    *(uint8_t*)0x7fff001fedfa = t934;
    *(uint8_t*)0x7fff001fedf9 = t935;
    *(uint64_t*)0x7fff001fedf8 = v13479;

    // 0x140eede7c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t929;
    *(uint8_t*)0x7fff001fee46 = t930;
    *(uint8_t*)0x7fff001fee45 = t931;
    *(uint8_t*)0x7fff001fee44 = t932;
    *(uint8_t*)0x7fff001fee43 = t933;
    *(uint8_t*)0x7fff001fee42 = t934;
    *(uint8_t*)0x7fff001fee41 = t935;
    *(uint64_t*)0x7fff001fee40 = v13479;

    // 0x140eede80: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v13461;

    // 0x140eedea1: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13558;

    // 0x140eedec5: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t936;
    *(uint8_t*)0x7fff001fee76 = t937;
    *(uint8_t*)0x7fff001fee75 = t938;
    *(uint8_t*)0x7fff001fee74 = t939;
    *(uint8_t*)0x7fff001fee73 = t940;
    *(uint8_t*)0x7fff001fee72 = t941;
    *(uint8_t*)0x7fff001fee71 = t942;
    *(uint64_t*)0x7fff001fee70 = v13592;

    // 0x140eedf26: movzx r10d, al
    *(bytes<0>*)<sym> = t943;
    *(bytes<0>*)<sym> = t944;

    // 0x140eedf6f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13776;

    // 0x140eedff2: mov qword ptr [rax + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v13923;

    // 0x140eee06c: mov qword ptr [rax + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t945;
    *(uint8_t*)0x7fff001fef36 = t946;
    *(uint8_t*)0x7fff001fef35 = t947;
    *(uint8_t*)0x7fff001fef34 = t948;
    *(uint8_t*)0x7fff001fef33 = t949;
    *(uint8_t*)0x7fff001fef32 = t950;
    *(uint8_t*)0x7fff001fef31 = t951;
    *(uint64_t*)0x7fff001fef30 = v14046;

    // 0x140eee09c: mov qword ptr [r15 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t952;
    *(uint8_t*)0x7fff001fef46 = t953;
    *(uint8_t*)0x7fff001fef45 = t954;
    *(uint8_t*)0x7fff001fef44 = t955;
    *(uint8_t*)0x7fff001fef43 = t956;
    *(uint8_t*)0x7fff001fef42 = t957;
    *(uint8_t*)0x7fff001fef41 = t958;
    *(uint64_t*)0x7fff001fef40 = v14092;

    // 0x140eee0ca: mov qword ptr [r15 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v14125;

    // 0x140eee0f4: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t959;
    *(uint8_t*)0x7fff001fef9e = t960;
    *(uint8_t*)0x7fff001fef9d = t961;
    *(uint8_t*)0x7fff001fef9c = t962;
    *(uint8_t*)0x7fff001fef9b = t963;
    *(uint8_t*)0x7fff001fef9a = t964;
    *(uint8_t*)0x7fff001fef99 = t965;
    *(uint64_t*)0x7fff001fef98 = v14156;

    // 0x140eee16f: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t966;
    *(uint8_t*)0x7fff001fefb6 = t967;
    *(uint8_t*)0x7fff001fefb5 = t968;
    *(uint8_t*)0x7fff001fefb4 = t969;
    *(uint8_t*)0x7fff001fefb3 = t970;
    *(uint8_t*)0x7fff001fefb2 = t971;
    *(uint8_t*)0x7fff001fefb1 = t972;
    *(uint64_t*)0x7fff001fefb0 = v14309;

    // 0x140eee1f0: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t973;
    *(uint8_t*)0x7fff001fefde = t974;
    *(uint8_t*)0x7fff001fefdd = t975;
    *(uint8_t*)0x7fff001fefdc = t976;
    *(uint8_t*)0x7fff001fefdb = t977;
    *(uint8_t*)0x7fff001fefda = t978;
    *(uint8_t*)0x7fff001fefd9 = t979;
    *(uint64_t*)0x7fff001fefd8 = v14458;

    // 0x14044b93e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x14044b943;

    // 0x14044b94b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xb9;
    *(uint64_t*)0x7fff001feff8 = 0x14044b94f;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t980;
    *(uint8_t*)0x7fff001feff6 = t981;
    *(uint8_t*)0x7fff001feff5 = t982;
    *(uint8_t*)0x7fff001feff4 = t983;
    *(uint8_t*)0x7fff001feff3 = t984;
    *(uint8_t*)0x7fff001feff2 = t985;
    *(uint8_t*)0x7fff001feff1 = t986;
    *(uint64_t*)0x7fff001feff0 = v14695;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t987;
    *(uint8_t*)0x7fff001fefee = t988;
    *(uint8_t*)0x7fff001fefed = t989;
    *(uint8_t*)0x7fff001fefec = t990;
    *(uint8_t*)0x7fff001fefeb = t991;
    *(uint8_t*)0x7fff001fefea = t992;
    *(uint8_t*)0x7fff001fefe9 = t993;
    *(uint64_t*)0x7fff001fefe8 = v14727;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t994;
    *(uint8_t*)0x7fff001fefe6 = t995;
    *(uint8_t*)0x7fff001fefe5 = t996;
    *(uint8_t*)0x7fff001fefe4 = t997;
    *(uint8_t*)0x7fff001fefe3 = t998;
    *(uint8_t*)0x7fff001fefe2 = t999;
    *(uint8_t*)0x7fff001fefe1 = t1000;
    *(uint64_t*)0x7fff001fefe0 = v14725;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60ce848: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
