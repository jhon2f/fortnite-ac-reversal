# Devirtualized pseudocode — chain driver_1403fdc79

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fdc79` |
| seed | `0xd6e224dc247ccf41` |
| insns_emulated | `4000` |
| expected_insns | `1162` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6bca965e8af35964` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2011 |
| raw mem_writes | 5567 |
| stmts after lifting | 4124 |
| constant-only writes before fold | 2190 |
| constant-only writes after fold  | 2190 |
| byte-stores coalesced | 197 |
| stmts killed by DCE | 1500 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.65 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4c5432be8336ae4e
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x6bca965e8af35966
```

## CSE common sub-expressions

```
    t1 = (v3254 * v3025)
    t2 = (v3260 & v3243)
    t3 = (v3278 >> 0x2a)
    t4 = zext<?>(v3295)
    t5 = (v3296 << 0x2a)
    t6 = (v3262 - v2853)
    t7 = (v3311 + v3304)
    t8 = (v3635 & v3243)
    t9 = zext<?>(v3667)
   t10 = (v3668 << 0x2a)
   t11 = (v3643 - v3683)
   t12 = (v3685 + v3676)
   t13 = (v3701 * v3142)
   t14 = zext<?>(v3716)
   t15 = zext<?>(v3769)
   t16 = zext<?>(v3772)
   t17 = zext<?>(v3780)
   t18 = zext<?>(v3788)
   t19 = zext<?>(v3805)
   t20 = zext<?>(v3821)
   t21 = zext<?>(v3831)
   t22 = concat(0x0, (((~(v3868) & ~(v3872)) == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3893)
   t24 = zext<?>(v3904)
   t25 = zext<?>(v3928)
   t26 = zext<?>(v3936)
   t27 = zext<?>(v3944)
   t28 = zext<?>(v3959)
   t29 = zext<?>(v3962)
   t30 = concat(extract<63:8>(v3832), (((~(v3979) & ~(v3983)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v3987)
   t32 = concat(extract<63:8>(v3988), ((v4001 == 1) ? 0x1 : 0x0))
   t33 = concat(0x0, ((((~(v3868) & ~(v3872)) == 1) ? 0x1 : 0x0) & ((v4001 == 1) ? 0x1 : 0x0)))
   t34 = concat(0x0, (((((~(v3868) & ~(v3872)) == 1) ? 0x1 : 0x0) & ((v4001 == 1) ? 0x1 : 0x0)) | (((~(v3979) & ~(v3983)) == 1) ? 0x1 : 0x0)))
   t35 = concat(extract<63:8>(v3832), 0x0)
   t36 = concat(extract<63:8>(v3988), 0x1)
   t37 = concat(extract<63:8>(v3963), extract<7:0>(v3962))
   t38 = concat(extract<63:8>(v3963), (extract<7:0>(v3962) + (((((~(v3868) & ~(v3872)) == 1) ? 0x1 : 0x0) & ((v4001 == 1) ? 0x1 : 0x0)) | (((~(v3979) & ~(v3983)) == 1) ? 0x1 : 0x0))))
   t39 = zext<?>(v4101)
   t40 = zext<?>(v4104)
   t41 = zext<?>(v4112)
   t42 = zext<?>(v4120)
   t43 = (v4179 * v3025)
   t44 = (v4187 ^ v4185)
   t45 = (v4191 * v4185)
   t46 = (v4202 >> 0x3c)
   t47 = (v4211 >> 0x20)
   t48 = (v4213 >> (zext<64>(extract<7:0>(v4204)) & 0x3f))
   t49 = (v4220 ^ v4198)
   t50 = (v4237 * v4185)
   t51 = (v4250 ^ v4248)
   t52 = (v4252 * v4248)
   t53 = (v4263 >> 0x3c)
   t54 = (v4272 >> 0x20)
   t55 = (v4274 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
   t56 = (v4281 ^ v4259)
   t57 = (v4288 * v4248)
   t58 = (v4244 ^ v4295)
   t59 = (v4308 ^ v4306)
   t60 = (v4323 * v4306)
   t61 = (v4334 >> 0x3c)
   t62 = (v4343 >> 0x20)
   t63 = (v4345 >> (zext<64>(extract<7:0>(v4336)) & 0x3f))
   t64 = (v4359 ^ v4299)
   t65 = (v4352 ^ v4330)
   t66 = (v4368 * v4306)
   t67 = (v4375 ^ v4295)
   t68 = (v4397 ^ v4379)
   t69 = (v4399 | v4361)
   t70 = concat(0x0, ((v4430 == 1) ? 0x1 : 0x0))
   t71 = (v4443 ^ v4441)
   t72 = (v4445 * v4441)
   t73 = (v4456 >> 0x3c)
   t74 = (v4465 >> 0x20)
   t75 = (v4467 >> (zext<64>(extract<7:0>(v4458)) & 0x3f))
   t76 = (v4474 ^ v4452)
   t77 = (v4481 * v4441)
   t78 = (v4488 ^ v4295)
   t79 = concat(0x0, ((v4507 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4520)
   t81 = zext<?>(v4523)
   t82 = (v4229 * v4531)
   t83 = (v4586 + v4410)
   t84 = (v5051 * v4524)
   t85 = (v5059 + v4736)
   t86 = (v5071 - v4965)
   t87 = (v5202 - v5160)
   t88 = (v5214 - v5212)
   t89 = (v5230 + v5222)
   t90 = (v5344 ^ v5340)
   t91 = (v5346 * v5340)
   t92 = (v5357 >> 0x3c)
   t93 = (v5366 >> 0x20)
   t94 = (v5368 >> (zext<64>(extract<7:0>(v5359)) & 0x3f))
   t95 = (v5375 ^ v5353)
   t96 = (v5400 * v5340)
   t97 = (v5413 ^ v5411)
   t98 = (v5415 * v5411)
   t99 = (v5426 >> 0x3c)
  t100 = (v5435 >> 0x20)
  t101 = (v5437 >> (zext<64>(extract<7:0>(v5428)) & 0x3f))
  t102 = (v5444 ^ v5422)
  t103 = (v5451 * v5411)
  t104 = (v5407 ^ v5458)
  t105 = (v5534 ^ v5527)
  t106 = concat(0x0, ((v5548 == 1) ? 0x1 : 0x0))
  t107 = (v5572 ^ v5570)
  t108 = (v5574 * v5570)
  t109 = (v5585 >> 0x3c)
  t110 = (v5594 >> 0x20)
  t111 = (v5596 >> (zext<64>(extract<7:0>(v5587)) & 0x3f))
  t112 = (v5603 ^ v5581)
  t113 = (v5610 * v5570)
  t114 = (v5617 ^ v5458)
  t115 = (v5628 ^ v5621)
  t116 = concat(0x9eeecbeec8b99b, ((v5635 == 1) ? 0x1 : 0x0))
  t117 = (v5656 ^ v5654)
  t118 = (v5660 * v5654)
  t119 = (v5671 >> 0x3c)
  t120 = (v5680 >> 0x20)
  t121 = (v5682 >> (zext<64>(extract<7:0>(v5673)) & 0x3f))
  t122 = (v5689 ^ v5667)
  t123 = (v5696 * v5654)
  t124 = zext<?>(v5707)
  t125 = concat(extract<63:8>(v5708), (((v5548 == 1) ? 0x1 : 0x0) & ((v5635 == 1) ? 0x1 : 0x0)))
  t126 = concat(extract<63:8>(v5708), 0x0)
  t127 = (v5703 ^ v5458)
  t128 = (v5731 ^ v5724)
  t129 = concat(0x0, ((v5745 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v5760)
  t131 = (v5658 ^ v5770)
  t132 = (v5772 * v5770)
  t133 = (v5783 >> 0x3c)
  t134 = (v5792 >> 0x20)
  t135 = (v5794 >> (zext<64>(extract<7:0>(v5785)) & 0x3f))
  t136 = (v5801 ^ v5779)
  t137 = (v5814 * v5770)
  t138 = (v5821 ^ v5458)
  t139 = (v5825 - v5832)
  t140 = (v5848 + v5840)
  t141 = (v6619 ^ v6617)
  t142 = (v6621 * v6617)
  t143 = (v6632 >> 0x3c)
  t144 = (v6641 >> 0x20)
  t145 = (v6643 >> (zext<64>(extract<7:0>(v6634)) & 0x3f))
  t146 = (v6650 ^ v6628)
  t147 = (v6657 * v6617)
  t148 = (v6664 ^ v4295)
  t149 = (v6696 - v5882)
  t150 = (v6764 + v6756)
  t151 = zext<?>(v6826)
  t152 = zext<?>(v6829)
  t153 = zext<?>(v6837)
  t154 = zext<?>(v6840)
  t155 = zext<?>(v6848)
  t156 = zext<?>(v6857)
  t157 = zext<?>(v6860)
  t158 = zext<?>(v6868)
  t159 = zext<?>(v6877)
  t160 = zext<?>(v6886)
  t161 = zext<?>(v6895)
  t162 = (v6903 >> 0x18)
  t163 = zext<?>(v6912)
  t164 = zext<?>(v6915)
  t165 = (v6923 >> 0x17)
  t166 = zext<?>(v6932)
  t167 = concat(0x0, (((~(v6949) & ~(v6953)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v6978)
  t169 = zext<?>(v6989)
  t170 = zext<?>(v6998)
  t171 = (v6999 << 0x18)
  t172 = (v6896 | v7009)
  t173 = zext<?>(v7023)
  t174 = zext<?>(v7031)
  t175 = (v7039 >> 0x30)
  t176 = (v6824 >> 0x2f)
  t177 = zext<?>(v7055)
  t178 = concat(0x0, (((~(v7072) & ~(v7076)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v7095)
  t180 = zext<?>(v7104)
  t181 = concat(0x0, ((v7125 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v7129)
  t183 = zext<?>(v7137)
  t184 = zext<?>(v7145)
  t185 = concat(extract<63:16>(v7041), (extract<15:0>(v7041) + zext<?>(v7156)))
  t186 = zext<?>(v7170)
  t187 = (v7179 & v7016)
  t188 = zext<?>(v7188)
  t189 = (v7189 << 0x30)
  t190 = (v7181 | v7197)
  t191 = (v7261 - v7204)
  t192 = (v7204 + v7271)
  t193 = (v7283 - v7275)
  t194 = (v7244 + v7285)
  t195 = (v7263 - v7305)
  t196 = (v7337 + v7329)
  t197 = (v7355 - v7275)
  t198 = (v7394 + v7386)
  t199 = concat(extract<63:8>(v7275), 0x1)
  t200 = concat(extract<63:8>(v7275), 0x37)
  t201 = zext<?>(v7830)
  t202 = concat(extract<63:8>(v7831), 0x0)
  t203 = zext<?>(v7849)
  t204 = zext<?>(v7877)
  t205 = concat(extract<63:8>(v7878), (((v4507 == 1) ? 0x1 : 0x0) & v4438))
  t206 = zext<?>(v7888)
  t207 = (v7992 | v5543)
  t208 = (v8003 - v8001)
  t209 = (v7994 | v5630)
  t210 = concat(0x0, ((v8027 == 0) ? 0x1 : 0x0))
  t211 = concat(0x0, (((v8027 == 0) ? 0x1 : 0x0) | 0x1))
  t212 = concat(0x0, ((((v8027 == 0) ? 0x1 : 0x0) | 0x1) & 0x37))
  t213 = zext<?>(v8129)
  t214 = (v8146 * v8005)
  t215 = (v8153 + v8001)
  t216 = zext<?>(v8219)
  t217 = zext<?>(v8222)
  t218 = zext<?>(v8230)
  t219 = zext<?>(v8257)
  t220 = zext<?>(v8272)
  t221 = zext<?>(v8315)
  t222 = zext<?>(v8336)
  t223 = zext<?>(v8359)
  t224 = (v8364 * v8360)
  t225 = (v8491 - v8469)
  t226 = (v8513 + v8505)
  t227 = (v8809 - v8807)
  t228 = zext<?>(v8990)
  t229 = zext<?>(v8993)
  t230 = zext<?>(v9001)
  t231 = zext<?>(v9004)
  t232 = (v9012 >> 0x18)
  t233 = zext<?>(v9021)
  t234 = zext<?>(v9024)
  t235 = zext<?>(v9040)
  t236 = zext<?>(v9049)
  t237 = (v9041 << 0x18)
  t238 = (v9005 | v9057)
  t239 = (v9082 >> 0x30)
  t240 = concat(extract<63:16>(v9084), (extract<15:0>(v9084) + zext<?>(v9093)))
  t241 = (v9303 & v9064)
  t242 = zext<?>(v9313)
  t243 = (v9314 << 0x30)
  t244 = (v9305 | v9316)
  t245 = (v9332 - v9323)
  t246 = (v10352 - v10354)
  t247 = (v10356 + v10332)
  t248 = (v10372 + v10364)
  t249 = (v10386 ^ v10382)
  t250 = (v10388 * v10382)
  t251 = (v10399 >> 0x3c)
  t252 = (v10408 >> 0x20)
  t253 = (v10410 >> (zext<64>(extract<7:0>(v10401)) & 0x3f))
  t254 = (v10426 ^ v10424)
  t255 = (v10430 * v10424)
  t256 = (v10441 >> 0x3c)
  t257 = (v10450 >> 0x20)
  t258 = (v10452 >> (zext<64>(extract<7:0>(v10443)) & 0x3f))
  t259 = (v10417 ^ v10395)
  t260 = (v10466 * v10382)
  t261 = (v10459 ^ v10437)
  t262 = (v10477 * v10424)
  t263 = (v10490 ^ v10488)
  t264 = (v10492 * v10488)
  t265 = (v10503 >> 0x3c)
  t266 = (v10512 >> 0x20)
  t267 = (v10514 >> (zext<64>(extract<7:0>(v10505)) & 0x3f))
  t268 = (v10521 ^ v10499)
  t269 = (v10528 * v10488)
  t270 = (v10535 ^ v10473)
  t271 = (v10548 ^ v10546)
  t272 = (v10550 * v10546)
  t273 = (v10561 >> 0x3c)
  t274 = (v10570 >> 0x20)
  t275 = (v10572 >> (zext<64>(extract<7:0>(v10563)) & 0x3f))
  t276 = (v10586 ^ v10539)
  t277 = (v10579 ^ v10557)
  t278 = (v10595 * v10546)
  t279 = (v10602 ^ v10473)
  t280 = (v10613 ^ v10606)
  t281 = (v10637 + v10354)
  t282 = (v10484 ^ v10473)
  t283 = (v10678 + v10660)
  t284 = (v10615 | v10588)
  t285 = concat(0x0, ((v10700 == 1) ? 0x1 : 0x0))
  t286 = (v10706 ^ v10704)
  t287 = (v10708 * v10704)
  t288 = (v10719 >> 0x3c)
  t289 = (v10728 >> 0x20)
  t290 = (v10730 >> (zext<64>(extract<7:0>(v10721)) & 0x3f))
  t291 = (v10737 ^ v10715)
  t292 = (v10744 * v10704)
  t293 = (v10751 ^ v10473)
  t294 = concat(0x0, ((v10770 == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v10776)
  t296 = (v10680 * v10784)
  t297 = (v11165 - v10984)
  t298 = (v11175 + v11167)
  t299 = (v11185 + v10984)
  t300 = (v11406 - v11189)
  t301 = (v11610 - v11189)
  t302 = (v11612 - v11420)
  t303 = (v11668 + v11620)
  t304 = (v11693 + v11189)
  t305 = (v11714 - v11706)
  t306 = (v11735 - v11189)
  t307 = (v11746 - v11420)
  t308 = (v11762 - v11742)
  t309 = (v11778 + v11770)
  t310 = (v11792 ^ v11788)
  t311 = (v11794 * v11788)
  t312 = (v11805 >> 0x3c)
  t313 = (v11814 >> 0x20)
  t314 = (v11816 >> (zext<64>(extract<7:0>(v11807)) & 0x3f))
  t315 = (v11832 ^ v11830)
  t316 = (v11834 * v11830)
  t317 = (v11845 >> 0x3c)
  t318 = (v11854 >> 0x20)
  t319 = (v11856 >> (zext<64>(extract<7:0>(v11847)) & 0x3f))
  t320 = (v11823 ^ v11801)
  t321 = (v11870 * v11788)
  t322 = (v11863 ^ v11841)
  t323 = (v11881 * v11830)
  t324 = (v11888 ^ v11877)
  t325 = concat(0x0, ((v11940 == 1) ? 0x1 : 0x0))
  t326 = zext<?>(v11944)
  t327 = (v11790 ^ v11954)
  t328 = (v11958 * v11954)
  t329 = (v11969 >> 0x3c)
  t330 = (v11978 >> 0x20)
  t331 = (v11980 >> (zext<64>(extract<7:0>(v11971)) & 0x3f))
  t332 = (v11987 ^ v11965)
  t333 = (v11994 * v11954)
  t334 = zext<?>(v12007)
  t335 = (v12001 ^ v11877)
  t336 = concat(0x0, ((v12037 == 1) ? 0x1 : 0x0))
  t337 = (v12043 ^ v12041)
  t338 = (v12047 * v12041)
  t339 = (v12058 >> 0x3c)
  t340 = (v12067 >> 0x20)
  t341 = (v12069 >> (zext<64>(extract<7:0>(v12060)) & 0x3f))
  t342 = (v12076 ^ v12054)
  t343 = (v12100 * v12041)
  t344 = (v12107 ^ v11877)
  t345 = concat(0x0, ((v12133 == 1) ? 0x1 : 0x0))
  t346 = zext<?>(v12137)
  t347 = zext<?>(v12140)
  t348 = zext<?>(v12148)
  t349 = (v12045 ^ v12158)
  t350 = (v12160 * v12158)
  t351 = (v12171 >> 0x3c)
  t352 = (v12180 >> 0x20)
  t353 = (v12182 >> (zext<64>(extract<7:0>(v12173)) & 0x3f))
  t354 = (v12189 ^ v12167)
  t355 = (v12196 * v12158)
  t356 = (v12203 ^ v11877)
  t357 = (v12207 - v11189)
  t358 = (v12214 - v11420)
  t359 = (v12230 - v11742)
  t360 = (v12238 - v11914)
  t361 = (v12254 + v12246)
  t362 = (v11189 + v9103)
  t363 = (v12264 + v11693)
  t364 = (v12272 + v11742)
  t365 = (v12280 + v11914)
  t366 = (v12296 + v12288)
  t367 = (v12256 * v12156)
  t368 = (v12298 + v12306)
  t369 = (v12388 + v12386)
  t370 = (v12396 * v12388)
  t371 = (v12398 + v12430)
  t372 = (v12430 + v12388)
  t373 = (v12446 - v12464)
  t374 = (v12454 - v12464)
  t375 = (v12476 - v12494)
  t376 = (v12484 + v12494)
  t377 = (v12514 + v12506)
  t378 = (v12498 * v12156)
  t379 = (v12516 + v12524)
  t380 = (v12560 & v12562)
  t381 = (v12564 + v12564)
  t382 = (v12579 + v12562)
  t383 = (v12581 - v12571)
  t384 = (v12601 & v12599)
  t385 = (v12589 & v12599)
  t386 = (v12617 >> 0x26)
  t387 = (v12562 >> 0x25)
  t388 = zext<?>(v12633)
  t389 = zext<?>(v12649)
  t390 = (v12591 & v12599)
  t391 = zext<?>(v12673)
  t392 = zext<?>(v12682)
  t393 = (v12683 << 0x26)
  t394 = (v12691 | v12658)
  t395 = (v12750 - v12698)
  t396 = (v12752 * v12743)
  t397 = (v12760 + v12698)
  t398 = (v12783 | v12310)
  t399 = (v12792 | v12492)
  t400 = (v12808 * v12799)
  t401 = (v12814 + v12810)
  t402 = (v12816 * v9144)
  t403 = zext<?>(v12839)
  t404 = zext<?>(v12849)
  t405 = zext<?>(v12857)
  t406 = zext<?>(v12876)
  t407 = zext<?>(v12898)
  t408 = (v13066 * v12743)
  t409 = (v13115 * v12799)
  t410 = (v13135 + v13123)
  t411 = (v13162 - v9596)
  t412 = (v13172 + v13164)
  t413 = (v13174 * v12743)
  t414 = (v13182 + v9617)
  t415 = (v13205 | v12806)
  t416 = (v13219 * v13212)
  t417 = (v13225 + v13221)
  t418 = (v13227 * v9250)
  t419 = (v13271 & 0xffffffffffffff00)
  t420 = (v13280 | v13273)
  t421 = (v13331 * v13282)
  t422 = (v13333 - v13269)
  t423 = (v13273 - v13269)
  t424 = (v13437 - v13416)
  t425 = (v13445 + v13435)
  t426 = (v13461 + v13416)
  t427 = (v13404 + v13465)
  t428 = -(v13465)
  t429 = (v13481 * v13489)
  t430 = (v13491 + v13473)
  t431 = (v13577 + v10660)
  t432 = (v13579 * v13587)
  t433 = (v13593 - v13589)
  t434 = (v13603 + v13595)
  t435 = (v13615 + v13589)
  t436 = (v13627 - v13619)
  t437 = (v13639 + v13619)
  t438 = (v13651 - v13643)
  t439 = (v13661 + v13653)
  t440 = (v13685 - v13677)
  t441 = (v13677 + v9103)
  t442 = (v13703 + v13695)
  t443 = (v13705 + v13713)
  t444 = (v13736 | v13587)
  t445 = (v13745 * v13738)
  t446 = (v13758 * v13738)
  t447 = (v13764 + v13760)
  t448 = (v13760 - v13774)
  t449 = (v13786 + v13778)
  t450 = (v13778 - v13796)
  t451 = (v13808 + v13800)
  t452 = (v13800 - v13818)
  t453 = (v13830 + v13822)
  t454 = (v13832 * v13489)
  t455 = (v13747 + v13109)
  t456 = (v13844 + v13774)
  t457 = (v13852 + v13796)
  t458 = (v13860 + v13818)
  t459 = (v13868 + v13840)
  t460 = (v13884 + v13876)
  t461 = (v13886 + v12312)
  t462 = (v14068 * v14066)
  t463 = (v14074 >> 0x20)
  t464 = (v14083 >> 0x3c)
  t465 = (v14076 >> (zext<64>(extract<7:0>(v14085)) & 0x3f))
  t466 = (v14092 ^ v14070)
  t467 = (v14101 * v14066)
  t468 = (v14108 ^ v14062)
  t469 = (v14064 << 0x30)
  t470 = (v14119 | v13958)
  t471 = (v14133 * v14112)
  t472 = -(v14135)
  t473 = (v14151 * v14112)
  t474 = (v14157 ^ v14062)
  t475 = (v14159 ^ v14153)
  t476 = (v14173 * v14112)
  t477 = (v14179 - v14175)
  t478 = extract<63:56>(v2048)
  t479 = extract<55:48>(v2048)
  t480 = extract<47:40>(v2048)
  t481 = extract<39:32>(v2048)
  t482 = extract<31:24>(v2048)
  t483 = extract<23:16>(v2048)
  t484 = extract<15:8>(v2048)
  t485 = extract<63:56>(v2050)
  t486 = extract<55:48>(v2050)
  t487 = extract<47:40>(v2050)
  t488 = extract<39:32>(v2050)
  t489 = extract<31:24>(v2050)
  t490 = extract<23:16>(v2050)
  t491 = extract<15:8>(v2050)
  t492 = extract<63:56>(v2054)
  t493 = extract<55:48>(v2054)
  t494 = extract<47:40>(v2054)
  t495 = extract<39:32>(v2054)
  t496 = extract<31:24>(v2054)
  t497 = extract<23:16>(v2054)
  t498 = extract<15:8>(v2054)
  t499 = extract<63:56>(v2058)
  t500 = extract<55:48>(v2058)
  t501 = extract<47:40>(v2058)
  t502 = extract<39:32>(v2058)
  t503 = extract<31:24>(v2058)
  t504 = extract<23:16>(v2058)
  t505 = extract<15:8>(v2058)
  t506 = extract<63:56>(v2056)
  t507 = extract<55:48>(v2056)
  t508 = extract<47:40>(v2056)
  t509 = extract<39:32>(v2056)
  t510 = extract<31:24>(v2056)
  t511 = extract<23:16>(v2056)
  t512 = extract<15:8>(v2056)
  t513 = extract<63:56>(v2051)
  t514 = extract<55:48>(v2051)
  t515 = extract<47:40>(v2051)
  t516 = extract<39:32>(v2051)
  t517 = extract<31:24>(v2051)
  t518 = extract<23:16>(v2051)
  t519 = extract<15:8>(v2051)
  t520 = extract<63:56>(v2053)
  t521 = extract<55:48>(v2053)
  t522 = extract<47:40>(v2053)
  t523 = extract<39:32>(v2053)
  t524 = extract<31:24>(v2053)
  t525 = extract<23:16>(v2053)
  t526 = extract<15:8>(v2053)
  t527 = extract<63:56>(v2055)
  t528 = extract<55:48>(v2055)
  t529 = extract<47:40>(v2055)
  t530 = extract<39:32>(v2055)
  t531 = extract<31:24>(v2055)
  t532 = extract<23:16>(v2055)
  t533 = extract<15:8>(v2055)
  t534 = extract<63:56>(v2057)
  t535 = extract<55:48>(v2057)
  t536 = extract<47:40>(v2057)
  t537 = extract<39:32>(v2057)
  t538 = extract<31:24>(v2057)
  t539 = extract<23:16>(v2057)
  t540 = extract<15:8>(v2057)
  t541 = extract<63:56>(v2403)
  t542 = extract<55:48>(v2403)
  t543 = extract<47:40>(v2403)
  t544 = extract<39:32>(v2403)
  t545 = extract<31:24>(v2403)
  t546 = extract<23:16>(v2403)
  t547 = extract<15:8>(v2403)
  t548 = extract<63:56>(v2059)
  t549 = extract<55:48>(v2059)
  t550 = extract<47:40>(v2059)
  t551 = extract<39:32>(v2059)
  t552 = extract<31:24>(v2059)
  t553 = extract<23:16>(v2059)
  t554 = extract<15:8>(v2059)
  t555 = extract<63:56>(v2049)
  t556 = extract<55:48>(v2049)
  t557 = extract<47:40>(v2049)
  t558 = extract<39:32>(v2049)
  t559 = extract<31:24>(v2049)
  t560 = extract<23:16>(v2049)
  t561 = extract<15:8>(v2049)
  t562 = extract<63:56>(v3025)
  t563 = extract<55:48>(v3025)
  t564 = extract<47:40>(v3025)
  t565 = extract<39:32>(v3025)
  t566 = extract<31:24>(v3025)
  t567 = extract<23:16>(v3025)
  t568 = extract<15:8>(v3025)
  t569 = extract<63:56>(v3038)
  t570 = extract<55:48>(v3038)
  t571 = extract<47:40>(v3038)
  t572 = extract<39:32>(v3038)
  t573 = extract<31:24>(v3038)
  t574 = extract<23:16>(v3038)
  t575 = extract<15:8>(v3038)
  t576 = extract<63:56>(v3051)
  t577 = extract<55:48>(v3051)
  t578 = extract<47:40>(v3051)
  t579 = extract<39:32>(v3051)
  t580 = extract<31:24>(v3051)
  t581 = extract<23:16>(v3051)
  t582 = extract<15:8>(v3051)
  t583 = extract<63:56>(v3064)
  t584 = extract<55:48>(v3064)
  t585 = extract<47:40>(v3064)
  t586 = extract<39:32>(v3064)
  t587 = extract<31:24>(v3064)
  t588 = extract<23:16>(v3064)
  t589 = extract<15:8>(v3064)
  t590 = extract<63:56>(v3129)
  t591 = extract<55:48>(v3129)
  t592 = extract<47:40>(v3129)
  t593 = extract<39:32>(v3129)
  t594 = extract<31:24>(v3129)
  t595 = extract<23:16>(v3129)
  t596 = extract<15:8>(v3129)
  t597 = extract<63:56>(v3142)
  t598 = extract<55:48>(v3142)
  t599 = extract<47:40>(v3142)
  t600 = extract<39:32>(v3142)
  t601 = extract<31:24>(v3142)
  t602 = extract<23:16>(v3142)
  t603 = extract<15:8>(v3142)
  t604 = (extract<31:0>(v3280) + zext<?>(v3289))
  t605 = (extract<31:0>(v3280) + zext<?>(v3661))
  t606 = extract<31:0>(v3703)
  t607 = extract<31:0>(v3719)
  t608 = (v3769 & 0x7fff)
  t609 = (v3716 & 0x7fff)
  t610 = extract<63:56>(v3719)
  t611 = extract<55:48>(v3719)
  t612 = extract<47:40>(v3719)
  t613 = extract<39:32>(v3719)
  t614 = extract<31:24>(v3719)
  t615 = extract<23:16>(v3719)
  t616 = extract<15:8>(v3719)
  t617 = (v3805 >> 0xf)
  t618 = (v3821 & 0x7fff)
  t619 = (extract<15:0>(v3772) - extract<15:0>(v3780))
  t620 = (v3821 + extract<31:0>(v3874))
  t621 = (v3893 & 0x7fff)
  t622 = (0x7fff & v3893)
  t623 = (v3893 << 0xf)
  t624 = (v3936 | v3788)
  t625 = extract<31:0>(v3808)
  t626 = (v3959 >> 0x1e)
  t627 = (extract<15:0>(v3831) - extract<15:0>(v3904))
  t628 = extract<31:0>(v3874)
  t629 = (v3987 & 0x7fff)
  t630 = (extract<7:0>(v3962) + (((((~(v3868) & ~(v3872)) == 1) ? 0x1 : 0x0) & ((v4001 == 1) ? 0x1 : 0x0)) | (((~(v3979) & ~(v3983)) == 1) ? 0x1 : 0x0)))
  t631 = zext<?>(v4100)
  t632 = (v4101 << 0x1e)
  t633 = (v3944 & 0x3fffffff)
  t634 = (v4112 | v4104)
  t635 = extract<31:24>(v4120)
  t636 = extract<23:16>(v4120)
  t637 = extract<15:8>(v4120)
  t638 = extract<63:56>(v4189)
  t639 = extract<55:48>(v4189)
  t640 = extract<47:40>(v4189)
  t641 = extract<39:32>(v4189)
  t642 = extract<31:24>(v4189)
  t643 = extract<23:16>(v4189)
  t644 = extract<15:8>(v4189)
  t645 = extract<63:56>(v4295)
  t646 = extract<55:48>(v4295)
  t647 = extract<47:40>(v4295)
  t648 = extract<39:32>(v4295)
  t649 = extract<31:24>(v4295)
  t650 = extract<23:16>(v4295)
  t651 = extract<15:8>(v4295)
  t652 = extract<31:0>(v4432)
  t653 = (v4492 - v4499)
  t654 = ((v4507 == 1) ? 0x1 : 0x0)
  t655 = extract<31:0>(v4511)
  t656 = (v4520 & extract<31:0>(v4511))
  t657 = extract<63:56>(v4524)
  t658 = extract<55:48>(v4524)
  t659 = extract<47:40>(v4524)
  t660 = extract<39:32>(v4524)
  t661 = extract<31:24>(v4523)
  t662 = extract<23:16>(v4523)
  t663 = extract<15:8>(v4523)
  t664 = extract<63:56>(v5543)
  t665 = extract<55:48>(v5543)
  t666 = extract<47:40>(v5543)
  t667 = extract<39:32>(v5543)
  t668 = extract<31:24>(v5543)
  t669 = extract<23:16>(v5543)
  t670 = extract<15:8>(v5543)
  t671 = extract<31:0>(v5561)
  t672 = extract<63:56>(v5630)
  t673 = extract<55:48>(v5630)
  t674 = extract<47:40>(v5630)
  t675 = extract<39:32>(v5630)
  t676 = extract<31:24>(v5630)
  t677 = extract<23:16>(v5630)
  t678 = extract<15:8>(v5630)
  t679 = ((v5635 == 1) ? 0x1 : 0x0)
  t680 = extract<63:56>(v5740)
  t681 = extract<55:48>(v5740)
  t682 = extract<47:40>(v5740)
  t683 = extract<39:32>(v5740)
  t684 = extract<31:24>(v5740)
  t685 = extract<23:16>(v5740)
  t686 = extract<15:8>(v5740)
  t687 = extract<31:0>(v5758)
  t688 = ((v5745 == 1) ? 0x1 : 0x0)
  t689 = extract<63:56>(v6668)
  t690 = extract<55:48>(v6668)
  t691 = extract<47:40>(v6668)
  t692 = extract<39:32>(v6668)
  t693 = extract<31:24>(v6668)
  t694 = extract<23:16>(v6668)
  t695 = extract<15:8>(v6668)
  t696 = extract<31:0>(v6824)
  t697 = (v6826 & 0xffffff)
  t698 = (v6837 & 0x1f5ff)
  t699 = (v6840 + v6840)
  t700 = extract<31:0>((0xffffffffff81f5ff + v6824))
  t701 = (v6857 & 0xffffff)
  t702 = -(v6848)
  t703 = (v6868 + extract<31:0>(v6824))
  t704 = (v6877 + 0xff81f5ff)
  t705 = (v6886 & 0xffffff)
  t706 = extract<31:0>(v6905)
  t707 = (v6912 & 0xffffff)
  t708 = (extract<31:0>(v6925) & 0x5b3407)
  t709 = (v6895 - v6860)
  t710 = (v6860 - v6829)
  t711 = ((extract<31:0>(v6905) + 0xffad9a03) + zext<?>(v6972))
  t712 = (v6978 - v6932)
  t713 = (v6989 - extract<31:0>(v6955))
  t714 = (v6998 & 0xffffff)
  t715 = (v6978 & 0xffffff)
  t716 = (extract<31:0>(v7048) & 0x1fa53)
  t717 = (v7023 - v7031)
  t718 = (v6932 + extract<31:0>(v6955))
  t719 = -(v7095)
  t720 = (v7104 & 0xffffff)
  t721 = (extract<31:0>(v7127) & extract<31:0>(v6955))
  t722 = (v7129 | extract<31:0>(v7078))
  t723 = (v7137 + v7055)
  t724 = (v7031 - v6915)
  t725 = (extract<31:0>(v7162) - v7145)
  t726 = (v7170 + 0xfffffd29)
  t727 = (((v4507 == 1) ? 0x1 : 0x0) & v4438)
  t728 = zext<?>(v7887)
  t729 = extract<63:56>(v7434)
  t730 = extract<55:48>(v7434)
  t731 = extract<47:40>(v7434)
  t732 = extract<39:32>(v7434)
  t733 = extract<31:24>(v7434)
  t734 = extract<23:16>(v7434)
  t735 = extract<15:8>(v7434)
  t736 = extract<63:56>(v7532)
  t737 = extract<55:48>(v7532)
  t738 = extract<47:40>(v7532)
  t739 = extract<39:32>(v7532)
  t740 = extract<31:24>(v7532)
  t741 = extract<23:16>(v7532)
  t742 = extract<15:8>(v7532)
  t743 = ((((v8027 == 0) ? 0x1 : 0x0) | 0x1) & 0x37)
  t744 = zext<?>(v8128)
  t745 = extract<63:56>(v8157)
  t746 = extract<55:48>(v8157)
  t747 = extract<47:40>(v8157)
  t748 = extract<39:32>(v8157)
  t749 = extract<31:24>(v8157)
  t750 = extract<23:16>(v8157)
  t751 = extract<15:8>(v8157)
  t752 = extract<31:0>(v8217)
  t753 = (v8219 << 0x7)
  t754 = (v8222 ^ extract<31:0>(v8217))
  t755 = (v8230 >> 0x17)
  t756 = (v8257 ^ v8230)
  t757 = (v8272 << 0x1b)
  t758 = (v8315 ^ v8272)
  t759 = (v8336 * 0xb5a32b99)
  t760 = extract<63:56>(v8767)
  t761 = extract<55:48>(v8767)
  t762 = extract<47:40>(v8767)
  t763 = extract<39:32>(v8767)
  t764 = extract<31:24>(v8767)
  t765 = extract<23:16>(v8767)
  t766 = extract<15:8>(v8767)
  t767 = extract<31:0>(v8807)
  t768 = (v8990 & 0xffffff)
  t769 = extract<31:0>((0x10 + v8807))
  t770 = (v9001 & 0xffffff)
  t771 = extract<31:0>(v9014)
  t772 = (v9021 & 0xffffff)
  t773 = (v9004 - v8993)
  t774 = (extract<31:0>(v9014) + zext<?>(v9034))
  t775 = (0xffffff & v9040)
  t776 = extract<63:56>(v8807)
  t777 = extract<55:48>(v8807)
  t778 = extract<47:40>(v8807)
  t779 = extract<39:32>(v8807)
  t780 = extract<31:24>(v8807)
  t781 = extract<23:16>(v8807)
  t782 = extract<15:8>(v8807)
  t783 = (v9049 - v9024)
  t784 = extract<63:56>(v9118)
  t785 = extract<55:48>(v9118)
  t786 = extract<47:40>(v9118)
  t787 = extract<39:32>(v9118)
  t788 = extract<31:24>(v9118)
  t789 = extract<23:16>(v9118)
  t790 = extract<15:8>(v9118)
  t791 = extract<63:56>(v9131)
  t792 = extract<55:48>(v9131)
  t793 = extract<47:40>(v9131)
  t794 = extract<39:32>(v9131)
  t795 = extract<31:24>(v9131)
  t796 = extract<23:16>(v9131)
  t797 = extract<15:8>(v9131)
  t798 = extract<63:56>(v9144)
  t799 = extract<55:48>(v9144)
  t800 = extract<47:40>(v9144)
  t801 = extract<39:32>(v9144)
  t802 = extract<31:24>(v9144)
  t803 = extract<23:16>(v9144)
  t804 = extract<15:8>(v9144)
  t805 = extract<63:56>(v9157)
  t806 = extract<55:48>(v9157)
  t807 = extract<47:40>(v9157)
  t808 = extract<39:32>(v9157)
  t809 = extract<31:24>(v9157)
  t810 = extract<23:16>(v9157)
  t811 = extract<15:8>(v9157)
  t812 = extract<63:56>(v9211)
  t813 = extract<55:48>(v9211)
  t814 = extract<47:40>(v9211)
  t815 = extract<39:32>(v9211)
  t816 = extract<31:24>(v9211)
  t817 = extract<23:16>(v9211)
  t818 = extract<15:8>(v9211)
  t819 = extract<63:56>(v9237)
  t820 = extract<55:48>(v9237)
  t821 = extract<47:40>(v9237)
  t822 = extract<39:32>(v9237)
  t823 = extract<31:24>(v9237)
  t824 = extract<23:16>(v9237)
  t825 = extract<15:8>(v9237)
  t826 = extract<63:56>(v9250)
  t827 = extract<55:48>(v9250)
  t828 = extract<47:40>(v9250)
  t829 = extract<39:32>(v9250)
  t830 = extract<31:24>(v9250)
  t831 = extract<23:16>(v9250)
  t832 = extract<15:8>(v9250)
  t833 = (extract<15:0>(v9084) + zext<?>(v9093))
  t834 = zext<?>(v9312)
  t835 = extract<63:56>(v10641)
  t836 = extract<55:48>(v10641)
  t837 = extract<47:40>(v10641)
  t838 = extract<39:32>(v10641)
  t839 = extract<31:24>(v10641)
  t840 = extract<23:16>(v10641)
  t841 = extract<15:8>(v10641)
  t842 = extract<63:56>(v10660)
  t843 = extract<55:48>(v10660)
  t844 = extract<47:40>(v10660)
  t845 = extract<39:32>(v10660)
  t846 = extract<31:24>(v10660)
  t847 = extract<23:16>(v10660)
  t848 = extract<15:8>(v10660)
  t849 = (v10755 - v10762)
  t850 = (extract<31:0>(v10774) & extract<31:0>(v10702))
  t851 = extract<63:56>(v10777)
  t852 = extract<55:48>(v10777)
  t853 = extract<47:40>(v10777)
  t854 = extract<39:32>(v10777)
  t855 = extract<31:24>(v10776)
  t856 = extract<23:16>(v10776)
  t857 = extract<15:8>(v10776)
  t858 = extract<63:56>(v11420)
  t859 = extract<55:48>(v11420)
  t860 = extract<47:40>(v11420)
  t861 = extract<39:32>(v11420)
  t862 = extract<31:24>(v11420)
  t863 = extract<23:16>(v11420)
  t864 = extract<15:8>(v11420)
  t865 = extract<63:56>(v11693)
  t866 = extract<55:48>(v11693)
  t867 = extract<47:40>(v11693)
  t868 = extract<39:32>(v11693)
  t869 = extract<31:24>(v11693)
  t870 = extract<23:16>(v11693)
  t871 = extract<15:8>(v11693)
  t872 = (v11918 - v11925)
  t873 = extract<31:0>(v11942)
  t874 = ((v11940 == 1) ? 0x1 : 0x0)
  t875 = (v11944 & 0x1)
  t876 = (v12015 - v12022)
  t877 = extract<63:56>(v12085)
  t878 = extract<55:48>(v12085)
  t879 = extract<47:40>(v12085)
  t880 = extract<39:32>(v12085)
  t881 = extract<31:24>(v12085)
  t882 = extract<23:16>(v12085)
  t883 = extract<15:8>(v12085)
  t884 = (v12111 - v12118)
  t885 = extract<31:0>(v12039)
  t886 = (v12137 & extract<31:0>(v12135))
  t887 = (v12140 & v12007)
  t888 = extract<63:56>(v12312)
  t889 = extract<55:48>(v12312)
  t890 = extract<47:40>(v12312)
  t891 = extract<39:32>(v12312)
  t892 = extract<31:24>(v12312)
  t893 = extract<23:16>(v12312)
  t894 = extract<15:8>(v12312)
  t895 = extract<63:56>(v12320)
  t896 = extract<55:48>(v12320)
  t897 = extract<47:40>(v12320)
  t898 = extract<39:32>(v12320)
  t899 = extract<31:24>(v12320)
  t900 = extract<23:16>(v12320)
  t901 = extract<15:8>(v12320)
  t902 = extract<63:56>(v12528)
  t903 = extract<55:48>(v12528)
  t904 = extract<47:40>(v12528)
  t905 = extract<39:32>(v12528)
  t906 = extract<31:24>(v12528)
  t907 = extract<23:16>(v12528)
  t908 = extract<15:8>(v12528)
  t909 = (extract<31:0>(v12626) & 0x3ca1a4d)
  t910 = (v12610 - v12603)
  t911 = (extract<31:0>(v12619) + zext<?>(v12643))
  t912 = (v12610 - v12658)
  t913 = (v12649 - (v12633 + zext<?>(v12667)))
  t914 = (v12673 + 0x3e50d26)
  t915 = extract<63:56>(v12310)
  t916 = extract<55:48>(v12310)
  t917 = extract<47:40>(v12310)
  t918 = extract<39:32>(v12310)
  t919 = extract<31:24>(v12148)
  t920 = extract<23:16>(v12148)
  t921 = extract<15:8>(v12148)
  t922 = extract<63:56>(v12764)
  t923 = extract<55:48>(v12764)
  t924 = extract<47:40>(v12764)
  t925 = extract<39:32>(v12764)
  t926 = extract<31:24>(v12764)
  t927 = extract<23:16>(v12764)
  t928 = extract<15:8>(v12764)
  t929 = extract<63:56>(v12824)
  t930 = extract<55:48>(v12824)
  t931 = extract<47:40>(v12824)
  t932 = extract<39:32>(v12824)
  t933 = extract<31:24>(v12824)
  t934 = extract<23:16>(v12824)
  t935 = extract<15:8>(v12824)
  t936 = (extract<31:0>(v12039) & extract<31:0>(v11942))
  t937 = (extract<31:0>(v12135) & 0x1)
  t938 = (v12839 & v12849)
  t939 = (v12857 | 0x1)
  t940 = (0x1 | v12876)
  t941 = extract<63:56>(v13078)
  t942 = extract<55:48>(v13078)
  t943 = extract<47:40>(v13078)
  t944 = extract<39:32>(v13078)
  t945 = extract<31:24>(v13078)
  t946 = extract<23:16>(v13078)
  t947 = extract<15:8>(v13078)
  t948 = extract<63:56>(v13143)
  t949 = extract<55:48>(v13143)
  t950 = extract<47:40>(v13143)
  t951 = extract<39:32>(v13143)
  t952 = extract<31:24>(v13143)
  t953 = extract<23:16>(v13143)
  t954 = extract<15:8>(v13143)
  t955 = extract<63:56>(v13186)
  t956 = extract<55:48>(v13186)
  t957 = extract<47:40>(v13186)
  t958 = extract<39:32>(v13186)
  t959 = extract<31:24>(v13186)
  t960 = extract<23:16>(v13186)
  t961 = extract<15:8>(v13186)
  t962 = extract<63:56>(v13235)
  t963 = extract<55:48>(v13235)
  t964 = extract<47:40>(v13235)
  t965 = extract<39:32>(v13235)
  t966 = extract<31:24>(v13235)
  t967 = extract<23:16>(v13235)
  t968 = extract<15:8>(v13235)
  t969 = extract<63:56>(v13495)
  t970 = extract<55:48>(v13495)
  t971 = extract<47:40>(v13495)
  t972 = extract<39:32>(v13495)
  t973 = extract<31:24>(v13495)
  t974 = extract<23:16>(v13495)
  t975 = extract<15:8>(v13495)
  t976 = extract<63:56>(v13717)
  t977 = extract<55:48>(v13717)
  t978 = extract<47:40>(v13717)
  t979 = extract<39:32>(v13717)
  t980 = extract<31:24>(v13717)
  t981 = extract<23:16>(v13717)
  t982 = extract<15:8>(v13717)
  t983 = extract<63:56>(v13940)
  t984 = extract<55:48>(v13940)
  t985 = extract<47:40>(v13940)
  t986 = extract<39:32>(v13940)
  t987 = extract<31:24>(v13940)
  t988 = extract<23:16>(v13940)
  t989 = extract<15:8>(v13940)
  t990 = extract<63:56>(v13948)
  t991 = extract<55:48>(v13948)
  t992 = extract<47:40>(v13948)
  t993 = extract<39:32>(v13948)
  t994 = extract<31:24>(v13948)
  t995 = extract<23:16>(v13948)
  t996 = extract<15:8>(v13948)
  t997 = extract<63:56>(v13980)
  t998 = extract<55:48>(v13980)
  t999 = extract<47:40>(v13980)
  t1000 = extract<39:32>(v13980)
  t1001 = extract<31:24>(v13980)
  t1002 = extract<23:16>(v13980)
  t1003 = extract<15:8>(v13980)
  t1004 = extract<63:56>(v13978)
  t1005 = extract<55:48>(v13978)
  t1006 = extract<47:40>(v13978)
  t1007 = extract<39:32>(v13978)
  t1008 = extract<31:24>(v13978)
  t1009 = extract<23:16>(v13978)
  t1010 = extract<15:8>(v13978)
  t1011 = extract<7:0>(v14126)
  t1012 = (0x2 * extract<7:0>(v14126))
  t1013 = (0x3 * extract<7:0>(v14126))
  t1014 = (0x4 * extract<7:0>(v14126))
  t1015 = (0x5 * extract<7:0>(v14126))
  t1016 = (0x6 * extract<7:0>(v14126))
  t1017 = (0x7 * extract<7:0>(v14126))
  t1018 = (0x8 * extract<7:0>(v14126))
  t1019 = (0x9 * extract<7:0>(v14126))
  t1020 = (0xa * extract<7:0>(v14126))
  t1021 = (0xb * extract<7:0>(v14126))
  t1022 = (0xc * extract<7:0>(v14126))
  t1023 = (0xd * extract<7:0>(v14126))
  t1024 = (0xe * extract<7:0>(v14126))
  t1025 = (0xf * extract<7:0>(v14126))
  t1026 = (0x10 * extract<7:0>(v14126))
  t1027 = (0x11 * extract<7:0>(v14126))
  t1028 = (0x12 * extract<7:0>(v14126))
  t1029 = (0x13 * extract<7:0>(v14126))
  t1030 = (0x14 * extract<7:0>(v14126))
  t1031 = (0x15 * extract<7:0>(v14126))
  t1032 = (0x16 * extract<7:0>(v14126))
  t1033 = (0x17 * extract<7:0>(v14126))
  t1034 = (0x18 * extract<7:0>(v14126))
  t1035 = (0x19 * extract<7:0>(v14126))
  t1036 = (0x1a * extract<7:0>(v14126))
  t1037 = (0x1b * extract<7:0>(v14126))
  t1038 = (0x1c * extract<7:0>(v14126))
  t1039 = (0x1d * extract<7:0>(v14126))
  t1040 = (0x1e * extract<7:0>(v14126))
  t1041 = (0x1f * extract<7:0>(v14126))
  t1042 = (0x20 * extract<7:0>(v14126))
  t1043 = (0x21 * extract<7:0>(v14126))
  t1044 = (0x22 * extract<7:0>(v14126))
  t1045 = (0x23 * extract<7:0>(v14126))
  t1046 = (0x24 * extract<7:0>(v14126))
  t1047 = (0x25 * extract<7:0>(v14126))
  t1048 = (0x26 * extract<7:0>(v14126))
  t1049 = (0x27 * extract<7:0>(v14126))
  t1050 = (0x28 * extract<7:0>(v14126))
  t1051 = (0x29 * extract<7:0>(v14126))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14125c4e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408ccb22: mov rbp, rsp
    rbp = v2783;

    // 0x1408ccb2c: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1408ccb34: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x1408ccb6d: mov r8, rdi
    r8 = v2849;

    // 0x1408ccb77: mov r13, rdi
    r13 = v2853;

    // 0x1408ccb7d: mov rcx, r13
    rcx = v2857;

    // 0x1408ccb94: mov r15, r8
    r15 = v2851;

    // 0x1408ccba1: add rax, rdx
    rax = v2902;

    // 0x1408ccbd2: mov rsi, rcx
    rsi = v2966;

    // 0x1408ccbec: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1408ccc09: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1408ccc12: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1408ccc1b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1408ccc24: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1408ccc33: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1408ccc60: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1408ccc6f: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1408ccc7e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1408ccc8a: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1408cccb5: mov rcx, rbx
    rcx = v2805;

    // 0x1408ccce1: mov rdx, r9
    rdx = v3230;

    // 0x1408cccf1: imul r11, rsi
    r11 = t1;

    // 0x1408cccf5: lea rax, [r9 + r11]
    rax = v3256;

    // 0x1408cccf9: and rax, rcx
    rax = t2;

    // 0x1408cccfc: mov rsi, r9
    rsi = v3230;

    // 0x1408ccd03: mov r14, r11
    r14 = v3256;

    // 0x1408ccd06: shr r14, 0x2a
    r14 = t3;

    // 0x1408ccd0d: adc esi, r14d
    rsi = t4;

    // 0x1408ccd10: shl rsi, 0x2a
    rsi = t5;

    // 0x1408ccd14: sub rax, rdi
    rax = t6;

    // 0x1408ccd17: add rax, rsi
    rax = t7;

    // 0x1408ccd2b: mov rdi, r13
    rdi = v2857;

    // 0x1408ccd73: add rsi, rdx
    rsi = v3329;

    // 0x1408ccdab: sub rdx, rdi
    rdx = v3480;

    // 0x1408ccdbe: add rsi, rdi
    rsi = v3506;

    // 0x1408ccdc1: mov rdi, r8
    rdi = v3023;

    // 0x1408ccdc8: add rsi, r9
    rsi = v3514;

    // 0x1408cce09: imul rdx, rax
    rdx = v3563;

    // 0x1408cce10: mov r10, rbx
    r10 = v2805;

    // 0x1408cce1e: mov rax, rsi
    rax = v3542;

    // 0x1408cce24: add r11, rsi
    r11 = v3256;

    // 0x1408cce27: and r11, rcx
    r11 = t8;

    // 0x1408cce2a: mov rcx, rsi
    rcx = v3542;

    // 0x1408cce34: adc ecx, r14d
    rcx = t9;

    // 0x1408cce37: shl rcx, 0x2a
    rcx = t10;

    // 0x1408cce42: sub r11, rax
    r11 = t11;

    // 0x1408cce45: add r11, rcx
    r11 = t12;

    // 0x1408cce52: imul rax, qword ptr [rbp - 0x80]
    rax = t13;

    // 0x1408cce5d: lea r13d, [r9 + rax]
    r13 = t14;

    // 0x1408cce61: mov rbx, rax
    rbx = v3703;

    // 0x1408cce64: mov ecx, r13d
    rcx = t14;

    // 0x1408cce67: sub r13d, r8d
    r13 = t14;

    // 0x1408cce6a: sub r13d, r8d
    r13 = t14;

    // 0x1408cce71: mov r14, rdi
    r14 = v3522;

    // 0x1408cce84: mov r11d, ebx
    r11 = t15;

    // 0x1408cce87: and r11d, esi
    r11 = t16;

    // 0x1408cce8a: and ecx, esi
    rcx = t17;

    // 0x1408cce8c: and r13d, esi
    r13 = t18;

    // 0x1408cce95: mov eax, ebx
    rax = t19;

    // 0x1408cce97: mov rdi, rbx
    rdi = v3719;

    // 0x1408ccea1: shr eax, 0xf
    rax = t20;

    // 0x1408ccea4: lea r15d, [rdx + rax]
    r15 = t20;

    // 0x1408ccea8: and eax, esi
    rax = t21;

    // 0x1408ccebe: seta bl
    rbx = t22;

    // 0x1408ccecc: add r15d, ebx
    r15 = t23;

    // 0x1408ccecf: mov ecx, r15d
    rcx = t23;

    // 0x1408cced2: and ecx, esi
    rcx = t24;

    // 0x1408cced4: sub r15d, r12d
    r15 = t23;

    // 0x1408cced7: sub r15d, r11d
    r15 = t23;

    // 0x1408cceda: and esi, r15d
    rsi = t25;

    // 0x1408ccedd: shl r15d, 0xf
    r15 = t26;

    // 0x1408ccee1: or r15d, r13d
    r15 = t27;

    // 0x1408ccee8: mov r13d, edi
    r13 = t28;

    // 0x1408cceeb: shr r13d, 0x1e
    r13 = t29;

    // 0x1408ccef6: seta al
    rax = t30;

    // 0x1408ccef9: add edx, ebx
    rdx = t31;

    // 0x1408ccf01: sete dl
    rdx = t32;

    // 0x1408ccf04: and bl, dl
    rbx = t33;

    // 0x1408ccf06: or bl, al
    rbx = t34;

    // 0x1408ccf0b: seta al
    rax = t35;

    // 0x1408ccf1b: sete dl
    rdx = t36;

    // 0x1408ccf27: add r13b, r9b
    r13 = t37;

    // 0x1408ccf2a: add r13b, bl
    r13 = t38;

    // 0x1408ccf2d: sub r13b, r11b
    r13 = t38;

    // 0x1408ccf30: movzx eax, r13b
    rax = t39;

    // 0x1408ccf34: shl eax, 0x1e
    rax = t40;

    // 0x1408ccf37: and r15d, 0x3fffffff
    r15 = t41;

    // 0x1408ccf3e: or r15d, eax
    r15 = t42;

    // 0x1408ccf4f: mov r13, r10
    r13 = v3594;

    // 0x1408ccf52: mov rax, r10
    rax = v3594;

    // 0x1408ccf66: mov r15, qword ptr [rbp - 0x68]
    r15 = v2807;

    // 0x1408ccf7a: imul rax, qword ptr [rbp - 0x40]
    rax = t43;

    // 0x1408ccf89: mov r11, rax
    r11 = v4181;

    // 0x1408ccf8c: mov rsi, rax
    rsi = v4181;

    // 0x1408ccf8f: xor r11, rdi
    r11 = t44;

    // 0x1408ccf92: imul r11, rdi
    r11 = t45;

    // 0x1408ccf96: mov rcx, r11
    rcx = v4198;

    // 0x1408ccf99: shr rcx, 0x3c
    rcx = t46;

    // 0x1408ccf9d: mov rax, r11
    rax = v4198;

    // 0x1408ccfa0: shr rax, 0x20
    rax = t47;

    // 0x1408ccfa4: shr rax, cl
    rax = t48;

    // 0x1408ccfb4: xor rax, r11
    rax = t49;

    // 0x1408ccfb7: imul rax, rdi
    rax = t50;

    // 0x1408ccfc5: mov rdi, rsi
    rdi = v4189;

    // 0x1408ccfc8: xor rdi, rdx
    rdi = t51;

    // 0x1408ccfcb: imul rdi, rdx
    rdi = t52;

    // 0x1408ccfcf: mov rcx, rdi
    rcx = v4259;

    // 0x1408ccfd2: shr rcx, 0x3c
    rcx = t53;

    // 0x1408ccfd6: mov r9, rdi
    r9 = v4259;

    // 0x1408ccfd9: shr r9, 0x20
    r9 = t54;

    // 0x1408ccfdd: shr r9, cl
    r9 = t55;

    // 0x1408ccfe0: xor r9, rdi
    r9 = t56;

    // 0x1408ccfe3: imul r9, rdx
    r9 = t57;

    // 0x1408ccfe7: xor rax, r9
    rax = t58;

    // 0x1408ccff4: mov rdi, rsi
    rdi = v4189;

    // 0x1408ccff7: mov rbx, rsi
    rbx = v4189;

    // 0x1408ccffe: xor rdi, rdx
    rdi = t59;

    // 0x1408cd001: imul rdi, rdx
    rdi = t60;

    // 0x1408cd005: mov rcx, rdi
    rcx = v4330;

    // 0x1408cd008: shr rcx, 0x3c
    rcx = t61;

    // 0x1408cd00c: mov r11, rdi
    r11 = v4330;

    // 0x1408cd00f: shr r11, 0x20
    r11 = t62;

    // 0x1408cd013: shr r11, cl
    r11 = t63;

    // 0x1408cd020: xor rcx, rax
    rcx = t64;

    // 0x1408cd023: xor r11, rdi
    r11 = t65;

    // 0x1408cd026: imul r11, rdx
    r11 = t66;

    // 0x1408cd02a: xor r11, r9
    r11 = t67;

    // 0x1408cd03e: xor rdx, r11
    rdx = t68;

    // 0x1408cd041: mov rax, r12
    rax = v4135;

    // 0x1408cd050: or rdx, rcx
    rdx = t69;

    // 0x1408cd053: sete sil
    rsi = t70;

    // 0x1408cd067: mov rdi, rbx
    rdi = v4310;

    // 0x1408cd06a: xor rdi, rdx
    rdi = t71;

    // 0x1408cd06d: imul rdi, rdx
    rdi = t72;

    // 0x1408cd071: mov rcx, rdi
    rcx = v4452;

    // 0x1408cd074: shr rcx, 0x3c
    rcx = t73;

    // 0x1408cd078: mov r11, rdi
    r11 = v4452;

    // 0x1408cd07b: shr r11, 0x20
    r11 = t74;

    // 0x1408cd07f: shr r11, cl
    r11 = t75;

    // 0x1408cd082: xor r11, rdi
    r11 = t76;

    // 0x1408cd085: imul r11, rdx
    r11 = t77;

    // 0x1408cd089: xor r11, r9
    r11 = t78;

    // 0x1408cd09e: sete cl
    rcx = t79;

    // 0x1408cd0a7: mov edx, esi
    rdx = t80;

    // 0x1408cd0a9: and edx, ecx
    rdx = t81;

    // 0x1408cd0ab: mov r9, rdx
    r9 = v4524;

    // 0x1408cd0bc: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3542;

    // 0x1408cd0c0: mov r11, rsi
    r11 = v4546;

    // 0x1408cd0c3: xor r11, rdi
    r11 = v4544;

    // 0x1408cd0ca: mov rcx, r11
    rcx = v4557;

    // 0x1408cd0d1: mov rdx, r11
    rdx = v4557;

    // 0x1408cd0db: imul r8, r9
    r8 = t82;

    // 0x1408cd0df: add r8, rax
    r8 = t83;

    // 0x1408cd0f3: mov r11, rsi
    r11 = v4546;

    // 0x1408cd0f6: mov r10, rsi
    r10 = v4546;

    // 0x1408cd0f9: xor r11, rdi
    r11 = v4609;

    // 0x1408cd100: mov rcx, r11
    rcx = v4622;

    // 0x1408cd107: mov r9, r11
    r9 = v4622;

    // 0x1408cd149: mov r11, r15
    r11 = v4162;

    // 0x1408cd14c: mov rbx, r13
    rbx = v4137;

    // 0x1408cd190: mov r13, r10
    r13 = v4613;

    // 0x1408cd193: mov rdi, r10
    rdi = v4613;

    // 0x1408cd196: xor rdi, rdx
    rdi = v4781;

    // 0x1408cd19d: mov rcx, rdi
    rcx = v4794;

    // 0x1408cd1a4: mov r15, rdi
    r15 = v4794;

    // 0x1408cd1d5: mov rdi, r10
    rdi = v4613;

    // 0x1408cd1d8: xor rdi, rdx
    rdi = v4857;

    // 0x1408cd1df: mov rcx, rdi
    rcx = v4868;

    // 0x1408cd1e6: mov r15, rdi
    r15 = v4868;

    // 0x1408cd223: imul rcx, r12
    rcx = v4736;

    // 0x1408cd22b: mov rax, qword ptr [rbp - 0x58]
    rax = v2857;

    // 0x1408cd245: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2851;

    // 0x1408cd250: sub rdi, rax
    rdi = v4998;

    // 0x1408cd26d: mov r10, r11
    r10 = v4703;

    // 0x1408cd281: imul r11, qword ptr [rbp - 0x10]
    r11 = t84;

    // 0x1408cd286: add r11, r12
    r11 = t85;

    // 0x1408cd289: sub r11, rax
    r11 = v5063;

    // 0x1408cd28c: sub r11, rcx
    r11 = t86;

    // 0x1408cd295: add r8, rax
    r8 = v5095;

    // 0x1408cd298: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3408;

    // 0x1408cd2a0: sub r11, rdx
    r11 = v5079;

    // 0x1408cd2a3: add r8, rdx
    r8 = v5103;

    // 0x1408cd2a6: mov r14, qword ptr [rbp - 0x28]
    r14 = v3522;

    // 0x1408cd2ae: add r8, r11
    r8 = v5125;

    // 0x1408cd2cf: mov rbx, r10
    rbx = v5039;

    // 0x1408cd2e6: mov r10, rsi
    r10 = v5111;

    // 0x1408cd2e9: mov rax, qword ptr [rbp - 0x20]
    rax = v3051;

    // 0x1408cd2ed: sub rax, rcx
    rax = t87;

    // 0x1408cd2f0: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3077;

    // 0x1408cd2f7: sub rax, rdi
    rax = v5204;

    // 0x1408cd2fa: sub rax, rsi
    rax = t88;

    // 0x1408cd307: add rdx, rax
    rdx = t89;

    // 0x1408cd30d: add rcx, rdi
    rcx = v5240;

    // 0x1408cd327: xor r13, rdi
    r13 = v5266;

    // 0x1408cd32e: mov rcx, r13
    rcx = v5275;

    // 0x1408cd335: mov rsi, r13
    rsi = v5275;

    // 0x1408cd343: add rax, rdx
    rax = v5258;

    // 0x1408cd354: mov r11, rsi
    r11 = v5334;

    // 0x1408cd361: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3142;

    // 0x1408cd365: mov r8, rsi
    r8 = v5342;

    // 0x1408cd368: xor r8, rdi
    r8 = t90;

    // 0x1408cd36b: imul r8, rdi
    r8 = t91;

    // 0x1408cd36f: mov rcx, r8
    rcx = v5353;

    // 0x1408cd372: shr rcx, 0x3c
    rcx = t92;

    // 0x1408cd376: mov rdx, r8
    rdx = v5353;

    // 0x1408cd379: shr rdx, 0x20
    rdx = t93;

    // 0x1408cd37d: shr rdx, cl
    rdx = t94;

    // 0x1408cd387: xor rdx, r8
    rdx = t95;

    // 0x1408cd38a: imul rdx, rdi
    rdx = t96;

    // 0x1408cd398: mov r8, rsi
    r8 = v5342;

    // 0x1408cd39b: xor r8, rax
    r8 = t97;

    // 0x1408cd39e: imul r8, rax
    r8 = t98;

    // 0x1408cd3a2: mov rcx, r8
    rcx = v5422;

    // 0x1408cd3a5: shr rcx, 0x3c
    rcx = t99;

    // 0x1408cd3a9: mov rdi, r8
    rdi = v5422;

    // 0x1408cd3ac: shr rdi, 0x20
    rdi = t100;

    // 0x1408cd3b0: shr rdi, cl
    rdi = t101;

    // 0x1408cd3b3: xor rdi, r8
    rdi = t102;

    // 0x1408cd3b6: imul rdi, rax
    rdi = t103;

    // 0x1408cd3c7: imul r12, qword ptr [rbp - 0x70]
    r12 = v5464;

    // 0x1408cd3d8: mov r9, r15
    r9 = v5006;

    // 0x1408cd3e4: mov r14, rbx
    r14 = v5176;

    // 0x1408cd3f8: xor rdx, rdi
    rdx = t104;

    // 0x1408cd407: xor rcx, rdx
    rcx = t105;

    // 0x1408cd411: sete bl
    rbx = t106;

    // 0x1408cd424: mov r8, rsi
    r8 = v5342;

    // 0x1408cd427: xor r8, rdx
    r8 = t107;

    // 0x1408cd42a: imul r8, rdx
    r8 = t108;

    // 0x1408cd42e: mov rcx, r8
    rcx = v5581;

    // 0x1408cd431: shr rcx, 0x3c
    rcx = t109;

    // 0x1408cd435: mov r15, r8
    r15 = v5581;

    // 0x1408cd438: shr r15, 0x20
    r15 = t110;

    // 0x1408cd43c: shr r15, cl
    r15 = t111;

    // 0x1408cd43f: xor r15, r8
    r15 = t112;

    // 0x1408cd442: imul r15, rdx
    r15 = t113;

    // 0x1408cd446: xor r15, rdi
    r15 = t114;

    // 0x1408cd453: xor rcx, r15
    rcx = t115;

    // 0x1408cd45d: sete r11b
    r11 = t116;

    // 0x1408cd46f: mov r8, rsi
    r8 = v5342;

    // 0x1408cd472: mov r13, rsi
    r13 = v5342;

    // 0x1408cd475: xor r8, rdx
    r8 = t117;

    // 0x1408cd478: imul r8, rdx
    r8 = t118;

    // 0x1408cd47c: mov rcx, r8
    rcx = v5667;

    // 0x1408cd47f: shr rcx, 0x3c
    rcx = t119;

    // 0x1408cd483: mov r15, r8
    r15 = v5667;

    // 0x1408cd486: shr r15, 0x20
    r15 = t120;

    // 0x1408cd48a: shr r15, cl
    r15 = t121;

    // 0x1408cd48d: xor r15, r8
    r15 = t122;

    // 0x1408cd490: imul r15, rdx
    r15 = t123;

    // 0x1408cd494: mov edx, ebx
    rdx = t124;

    // 0x1408cd496: and dl, r11b
    rdx = t125;

    // 0x1408cd499: and dl, r9b
    rdx = t126;

    // 0x1408cd49c: xor r15, rdi
    r15 = t127;

    // 0x1408cd4ab: xor rcx, r15
    rcx = t128;

    // 0x1408cd4b5: sete sil
    rsi = t129;

    // 0x1408cd4b9: mov ebx, esi
    rbx = t130;

    // 0x1408cd4cb: xor r13, r8
    r13 = t131;

    // 0x1408cd4ce: imul r13, r8
    r13 = t132;

    // 0x1408cd4d2: mov rcx, r13
    rcx = v5779;

    // 0x1408cd4d5: shr rcx, 0x3c
    rcx = t133;

    // 0x1408cd4d9: mov r15, r13
    r15 = v5779;

    // 0x1408cd4dc: shr r15, 0x20
    r15 = t134;

    // 0x1408cd4e0: shr r15, cl
    r15 = t135;

    // 0x1408cd4ed: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3596;

    // 0x1408cd4f5: xor r15, r13
    r15 = t136;

    // 0x1408cd4f8: imul r15, r8
    r15 = t137;

    // 0x1408cd4fc: xor r15, rdi
    r15 = t138;

    // 0x1408cd4ff: add rax, r12
    rax = v5472;

    // 0x1408cd502: sub r15, rax
    r15 = t139;

    // 0x1408cd50f: add r13, r15
    r13 = t140;

    // 0x1408cd51f: add r13, rax
    r13 = v5832;

    // 0x1408cd52c: mov r8, rsi
    r8 = v5812;

    // 0x1408cd52f: xor r8, rdi
    r8 = v5890;

    // 0x1408cd536: mov rcx, r8
    rcx = v5901;

    // 0x1408cd53d: mov rdx, r8
    rdx = v5901;

    // 0x1408cd551: mov r15, rsi
    r15 = v5812;

    // 0x1408cd554: xor r15, r9
    r15 = v5930;

    // 0x1408cd55b: mov rcx, r15
    rcx = v5941;

    // 0x1408cd562: mov rax, r15
    rax = v5941;

    // 0x1408cd594: mov r8, rsi
    r8 = v5812;

    // 0x1408cd597: xor r8, rdx
    r8 = v6008;

    // 0x1408cd59e: mov rcx, r8
    rcx = v6019;

    // 0x1408cd5a5: mov r9, r8
    r9 = v6019;

    // 0x1408cd5f5: mov r8, rsi
    r8 = v5812;

    // 0x1408cd5ff: xor r8, rdx
    r8 = v6120;

    // 0x1408cd606: mov rcx, r8
    rcx = v6142;

    // 0x1408cd60d: mov r9, r8
    r9 = v6142;

    // 0x1408cd636: mov r9, rdx
    r9 = v6213;

    // 0x1408cd643: mov r8, rsi
    r8 = v5812;

    // 0x1408cd646: xor r8, rdx
    r8 = v6217;

    // 0x1408cd64d: mov rcx, r8
    rcx = v6228;

    // 0x1408cd654: mov rsi, r8
    rsi = v6228;

    // 0x1408cd66f: mov rcx, rsi
    rcx = v6268;

    // 0x1408cd675: sub rcx, r12
    rcx = v6288;

    // 0x1408cd68c: mov r10, r9
    r10 = v6316;

    // 0x1408cd69d: mov r11, qword ptr [rbp - 0x18]
    r11 = v3230;

    // 0x1408cd6a1: mov r15, r11
    r15 = v6338;

    // 0x1408cd6a4: xor r15, r9
    r15 = v6336;

    // 0x1408cd6ab: mov rcx, r15
    rcx = v6349;

    // 0x1408cd6b2: mov rdx, r15
    rdx = v6349;

    // 0x1408cd6c6: mov rdi, r11
    rdi = v6338;

    // 0x1408cd6c9: xor rdi, rsi
    rdi = v6378;

    // 0x1408cd6d0: mov rcx, rdi
    rcx = v6389;

    // 0x1408cd6d7: mov rax, rdi
    rax = v6389;

    // 0x1408cd709: mov rdi, r11
    rdi = v6338;

    // 0x1408cd70c: xor rdi, rdx
    rdi = v6456;

    // 0x1408cd713: mov rcx, rdi
    rcx = v6467;

    // 0x1408cd71a: mov r9, rdi
    r9 = v6467;

    // 0x1408cd748: mov r9, r11
    r9 = v6338;

    // 0x1408cd74b: xor r9, rsi
    r9 = v6530;

    // 0x1408cd752: mov rcx, r9
    rcx = v6541;

    // 0x1408cd759: mov rdi, r9
    rdi = v6541;

    // 0x1408cd791: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4189;

    // 0x1408cd795: xor rdx, rax
    rdx = t141;

    // 0x1408cd798: imul rdx, rax
    rdx = t142;

    // 0x1408cd79c: mov rcx, rdx
    rcx = v6628;

    // 0x1408cd79f: shr rcx, 0x3c
    rcx = t143;

    // 0x1408cd7a3: mov rsi, rdx
    rsi = v6628;

    // 0x1408cd7a6: shr rsi, 0x20
    rsi = t144;

    // 0x1408cd7aa: shr rsi, cl
    rsi = t145;

    // 0x1408cd7ad: xor rsi, rdx
    rsi = t146;

    // 0x1408cd7b0: imul rsi, rax
    rsi = t147;

    // 0x1408cd7b4: xor rsi, qword ptr [rbp - 0xf0]
    rsi = t148;

    // 0x1408cd7c3: add r15, r13
    r15 = v5882;

    // 0x1408cd7c6: mov rax, rsi
    rax = v6668;

    // 0x1408cd7c9: sub rax, r13
    rax = t149;

    // 0x1408cd7cc: sub rax, r12
    rax = v6698;

    // 0x1408cd7cf: sub rax, r8
    rax = v6706;

    // 0x1408cd7df: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3522;

    // 0x1408cd7ed: sub rax, rcx
    rax = v6714;

    // 0x1408cd7fa: add rdx, rax
    rdx = t150;

    // 0x1408cd804: add r15, rcx
    r15 = v6774;

    // 0x1408cd807: mov rax, qword ptr [rbp - 0x10]
    rax = v4524;

    // 0x1408cd815: add r15, rdx
    r15 = v6782;

    // 0x1408cd81d: mov r9, qword ptr [rbp - 0x140]
    r9 = v3064;

    // 0x1408cd824: mov edx, r9d
    rdx = t151;

    // 0x1408cd827: and edx, edi
    rdx = t152;

    // 0x1408cd829: mov eax, r9d
    rax = t153;

    // 0x1408cd82c: and eax, 0x1f5ff
    rax = t154;

    // 0x1408cd831: add eax, eax
    rax = t155;

    // 0x1408cd833: lea r8d, [r9 - 0x7e0a01]
    r8 = t156;

    // 0x1408cd83a: and r8d, edi
    r8 = t157;

    // 0x1408cd83d: neg eax
    rax = t158;

    // 0x1408cd83f: add eax, r9d
    rax = t159;

    // 0x1408cd842: add eax, 0xff81f5ff
    rax = t160;

    // 0x1408cd847: and eax, edi
    rax = t161;

    // 0x1408cd849: mov rcx, r9
    rcx = v6824;

    // 0x1408cd84c: shr rcx, 0x18
    rcx = t162;

    // 0x1408cd850: mov esi, ecx
    rsi = t163;

    // 0x1408cd852: and esi, edi
    rsi = t164;

    // 0x1408cd854: mov rbx, r9
    rbx = v6824;

    // 0x1408cd857: shr rbx, 0x17
    rbx = t165;

    // 0x1408cd85b: and ebx, 0x5b3407
    rbx = t166;

    // 0x1408cd867: seta r12b
    r12 = t167;

    // 0x1408cd872: mov r14, qword ptr [rbp - 0x138]
    r14 = v3739;

    // 0x1408cd879: mov r11d, dword ptr [rbp - 0x90]
    r11 = t42;

    // 0x1408cd887: adc ecx, 0xffad9a03
    rcx = t168;

    // 0x1408cd88d: mov edx, ecx
    rdx = t168;

    // 0x1408cd88f: sub edx, ebx
    rdx = t169;

    // 0x1408cd891: sub edx, r12d
    rdx = t170;

    // 0x1408cd894: mov r8d, edx
    r8 = t170;

    // 0x1408cd897: shl rdx, 0x18
    rdx = t171;

    // 0x1408cd89b: or rax, rdx
    rax = t172;

    // 0x1408cd89e: and r8d, edi
    r8 = t173;

    // 0x1408cd8a1: and ecx, edi
    rcx = t174;

    // 0x1408cd8a3: mov rdx, r9
    rdx = v6824;

    // 0x1408cd8a6: shr rdx, 0x30
    rdx = t175;

    // 0x1408cd8aa: shr r9, 0x2f
    r9 = t176;

    // 0x1408cd8ae: and r9d, 0x1fa53
    r9 = t177;

    // 0x1408cd8ba: seta dil
    rdi = t178;

    // 0x1408cd8be: mov r8, qword ptr [rbp - 0x108]
    r8 = v4662;

    // 0x1408cd8c5: mov r10, qword ptr [rbp - 0x100]
    r10 = v4679;

    // 0x1408cd8d0: add ebx, r12d
    rbx = t179;

    // 0x1408cd8d3: neg ebx
    rbx = t180;

    // 0x1408cd8de: sete r8b
    r8 = t181;

    // 0x1408cd8e2: and r8d, r12d
    r8 = t182;

    // 0x1408cd8e5: or r8d, edi
    r8 = t183;

    // 0x1408cd8e8: add r8d, r9d
    r8 = t184;

    // 0x1408cd8ed: adc dx, 0
    rdx = t185;

    // 0x1408cd8f1: sub edx, r8d
    rdx = t186;

    // 0x1408cd8fe: and rcx, rax
    rcx = t187;

    // 0x1408cd901: add edx, 0xfffffd29
    rdx = t188;

    // 0x1408cd907: shl rdx, 0x30
    rdx = t189;

    // 0x1408cd90b: or rcx, rdx
    rcx = t190;

    // 0x1408cd90e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5860;

    // 0x1408cd912: or rdx, qword ptr [rbp - 0xe0]
    rdx = v5493;

    // 0x1408cd927: mov r10, qword ptr [rbp - 0x68]
    r10 = v2807;

    // 0x1408cd93b: mov rax, rdx
    rax = v7213;

    // 0x1408cd93e: or rax, qword ptr [rbp - 0x70]
    rax = v4947;

    // 0x1408cd942: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3025;

    // 0x1408cd946: sub rsi, rcx
    rsi = t191;

    // 0x1408cd949: imul rax, rsi
    rax = v7263;

    // 0x1408cd94d: add rcx, rax
    rcx = t192;

    // 0x1408cd950: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4137;

    // 0x1408cd957: sub rdx, rcx
    rdx = t193;

    // 0x1408cd95a: add r13, rdx
    r13 = t194;

    // 0x1408cd962: add rax, r13
    rax = v7271;

    // 0x1408cd965: sub rsi, rax
    rsi = t195;

    // 0x1408cd968: mov rax, rsi
    rax = v7313;

    // 0x1408cd96b: mov r14, qword ptr [rbp - 0x38]
    r14 = v6316;

    // 0x1408cd973: sub rsi, rax
    rsi = v7313;

    // 0x1408cd980: add rdx, rsi
    rdx = t196;

    // 0x1408cd983: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6734;

    // 0x1408cd998: sub rsi, rcx
    rsi = t197;

    // 0x1408cd99b: sub rsi, r13
    rsi = v7362;

    // 0x1408cd99e: sub rsi, rax
    rsi = v7370;

    // 0x1408cd9a1: sub rsi, rdx
    rsi = v7378;

    // 0x1408cd9ae: add rdi, rsi
    rdi = t198;

    // 0x1408cd9b1: add r13, rcx
    r13 = v7275;

    // 0x1408cd9b4: add r13, rax
    r13 = v7404;

    // 0x1408cd9b7: add r13, rdx
    r13 = v7412;

    // 0x1408cd9ba: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6792;

    // 0x1408cd9c2: add r13, rdi
    r13 = v7420;

    // 0x1408cd9c5: mov rax, qword ptr [rbp - 0x60]
    rax = v3038;

    // 0x1408cd9c9: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5812;

    // 0x1408cd9d0: sub rax, rsi
    rax = v7442;

    // 0x1408cd9da: mov cl, byte ptr [rbp - 4]
    rcx = t199;

    // 0x1408cd9dd: or cl, r12b
    rcx = t200;

    // 0x1408cd9ee: or rbx, rdx
    rbx = v7428;

    // 0x1408cd9f5: or r11, rbx
    r11 = v7487;

    // 0x1408cd9f8: or r11, r14
    r11 = v7512;

    // 0x1408cd9fb: mov rbx, r14
    rbx = v7323;

    // 0x1408cd9fe: imul r11, rax
    r11 = v7446;

    // 0x1408cda02: add r11, rsi
    r11 = v7528;

    // 0x1408cda11: mov r10, qword ptr [rbp - 0x130]
    r10 = v4768;

    // 0x1408cda25: mov rax, qword ptr [rbp - 0x78]
    rax = v3542;

    // 0x1408cda29: mov rsi, rax
    rsi = v7562;

    // 0x1408cda2c: xor rsi, rdi
    rsi = v7560;

    // 0x1408cda33: mov rcx, rsi
    rcx = v7573;

    // 0x1408cda3a: mov rdx, rsi
    rdx = v7573;

    // 0x1408cda4e: xor rax, r8
    rax = v7602;

    // 0x1408cda55: mov rcx, rax
    rcx = v7611;

    // 0x1408cda5c: mov r9, rax
    r9 = v7611;

    // 0x1408cda8e: mov rax, rcx
    rax = v7671;

    // 0x1408cdab2: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2920;

    // 0x1408cdaeb: mov rax, qword ptr [rbp - 0x150]
    rax = v3103;

    // 0x1408cdaf5: mov r8, qword ptr [rbp - 0x158]
    r8 = v3090;

    // 0x1408cdaff: sub rax, rsi
    rax = v7761;

    // 0x1408cdb02: sbb r8, rcx
    r8 = v7771;

    // 0x1408cdb1f: mov r9, qword ptr [rbp - 0x50]
    r9 = v5139;

    // 0x1408cdb23: mov r10, qword ptr [rbp - 0x128]
    r10 = v5308;

    // 0x1408cdb2e: mov eax, dword ptr [rbp - 0x84]
    rax = t201;

    // 0x1408cdb34: and al, byte ptr [rbp - 0xa0]
    rax = t202;

    // 0x1408cdb3a: and al, byte ptr [rbp - 1]
    rax = t202;

    // 0x1408cdb40: mov r9d, dword ptr [rbp - 0x88]
    r9 = t203;

    // 0x1408cdb4e: mov r14, qword ptr [rbp - 0x68]
    r14 = v2807;

    // 0x1408cdb58: mov eax, dword ptr [rbp - 0x94]
    rax = t204;

    // 0x1408cdb5e: and al, byte ptr [rbp - 0x98]
    rax = t205;

    // 0x1408cdb64: movzx eax, al
    rax = t206;

    // 0x1408cdb79: add rdx, r8
    rdx = v7919;

    // 0x1408cdb7c: add rsi, qword ptr [rbp - 0x170]
    rsi = v2947;

    // 0x1408cdb8a: add rsi, rax
    rsi = v7923;

    // 0x1408cdb9a: mov rax, qword ptr [rbp - 0xb0]
    rax = v3116;

    // 0x1408cdba1: sub r8, rax
    r8 = v7968;

    // 0x1408cdba9: add r8, rax
    r8 = v7970;

    // 0x1408cdbac: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5740;

    // 0x1408cdbb3: or rdx, qword ptr [rbp - 0x120]
    rdx = t207;

    // 0x1408cdbba: mov r10, qword ptr [rbp - 0x180]
    r10 = v3155;

    // 0x1408cdbc1: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3129;

    // 0x1408cdbc8: sub rdi, r10
    rdi = t208;

    // 0x1408cdbd2: or rdx, qword ptr [rbp - 0x118]
    rdx = t209;

    // 0x1408cdbef: mov r15, qword ptr [rbp - 0x148]
    r15 = v2673;

    // 0x1408cdc16: setne cl
    rcx = t210;

    // 0x1408cdc19: or cl, r9b
    rcx = t211;

    // 0x1408cdc1c: and cl, r12b
    rcx = t212;

    // 0x1408cdc1f: movzx ecx, cl
    rcx = t213;

    // 0x1408cdc22: or rcx, qword ptr [rbp - 0x30]
    rcx = v8130;

    // 0x1408cdc26: or rcx, qword ptr [rbp - 0x60]
    rcx = v8132;

    // 0x1408cdc2a: or rcx, rbx
    rcx = v8139;

    // 0x1408cdc2d: imul rcx, rdi
    rcx = t214;

    // 0x1408cdc31: add rcx, r10
    rcx = t215;

    // 0x1408cdc45: mov r11, qword ptr [rbp - 0x70]
    r11 = v4947;

    // 0x1408cdc49: imul rdi, r11
    rdi = v8176;

    // 0x1408cdc5a: mov r8, qword ptr [rbp - 0x20]
    r8 = v7213;

    // 0x1408cdc6b: mov r12, qword ptr [rbp - 0x160]
    r12 = v3719;

    // 0x1408cdc72: mov ebx, r12d
    rbx = t216;

    // 0x1408cdc75: shl ebx, cl
    rbx = t217;

    // 0x1408cdc77: xor ebx, r12d
    rbx = t218;

    // 0x1408cdc83: mov r9d, ebx
    r9 = t218;

    // 0x1408cdc86: shr r9d, cl
    r9 = t219;

    // 0x1408cdc8d: xor r9d, ebx
    r9 = t220;

    // 0x1408cdc90: mov r13, qword ptr [rbp - 0x80]
    r13 = v3142;

    // 0x1408cdc94: mov rax, qword ptr [rbp - 0x78]
    rax = v3542;

    // 0x1408cdc98: sub r13, rax
    r13 = v8280;

    // 0x1408cdca9: mov r10d, r9d
    r10 = t220;

    // 0x1408cdcaf: shl r10d, cl
    r10 = t221;

    // 0x1408cdcb2: mov r14, qword ptr [rbp - 0x38]
    r14 = v6316;

    // 0x1408cdcbd: xor r10d, r9d
    r10 = t222;

    // 0x1408cdccc: imul r10d, ebx
    r10 = t223;

    // 0x1408cdcda: imul rcx, r10
    rcx = t224;

    // 0x1408cdcde: add r8, rax
    r8 = v8282;

    // 0x1408cdce1: sub rcx, r8
    rcx = v8366;

    // 0x1408cdce4: mov r13, qword ptr [rbp - 0x18]
    r13 = v6734;

    // 0x1408cdcec: mov r9, r12
    r9 = v8217;

    // 0x1408cdcef: sub r9, r8
    r9 = v8392;

    // 0x1408cdcf2: sub r9, rcx
    r9 = v8394;

    // 0x1408cdcf5: add rcx, r8
    rcx = v8370;

    // 0x1408cdcf8: mov rax, qword ptr [rbp - 0x10]
    rax = v6792;

    // 0x1408cdd00: add rcx, r9
    rcx = v8420;

    // 0x1408cdd0a: mov r12, qword ptr [rbp - 0x58]
    r12 = v5382;

    // 0x1408cdd0e: mov r8, qword ptr [rbp - 0x110]
    r8 = v6268;

    // 0x1408cdd29: lea r8, [r12 + rcx]
    r8 = v8443;

    // 0x1408cdd2d: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3004;

    // 0x1408cdd44: mov r9, qword ptr [rbp - 0x48]
    r9 = v6668;

    // 0x1408cdd48: sub r9, r8
    r9 = t225;

    // 0x1408cdd4f: sub r9, r10
    r9 = v8493;

    // 0x1408cdd5c: add r8, r9
    r8 = t226;

    // 0x1408cdd62: add r12, rcx
    r12 = v8523;

    // 0x1408cdd65: add r12, r10
    r12 = v8531;

    // 0x1408cdd79: add rcx, r8
    rcx = v8549;

    // 0x1408cdd97: sub rdi, rsi
    rdi = v8180;

    // 0x1408cddb6: imul r11, r9
    r11 = v8623;

    // 0x1408cddba: sub rdi, r8
    rdi = v8601;

    // 0x1408cddc4: sub rdi, r9
    rdi = v8629;

    // 0x1408cddce: sub rdi, rdx
    rdi = v8649;

    // 0x1408cdde9: add r11, rsi
    r11 = v8691;

    // 0x1408cddec: add r11, r8
    r11 = v8699;

    // 0x1408cddef: add r11, r9
    r11 = v8707;

    // 0x1408cddf2: add r11, rdx
    r11 = v8715;

    // 0x1408cddf5: add r11, r10
    r11 = v8723;

    // 0x1408cde09: mov r12, r15
    r12 = v8044;

    // 0x1408cde13: pop rbp
    rbp = v2057;

    // 0x1406addb4: mov rbp, rsp
    rbp = v8772;

    // 0x1406addbe: mov r13, r12
    r13 = v8757;

    // 0x1406addc8: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1406addd7: sub rcx, rdx
    rcx = t227;

    // 0x1406addda: mov r14, qword ptr [r12 + 0x198]
    r14 = v8561;

    // 0x1406ade3e: mov rsi, rdi
    rsi = v8917;

    // 0x1406ade41: or rsi, r12
    rsi = v8868;

    // 0x1406ade48: imul rcx, rsi
    rcx = v8811;

    // 0x1406ade71: mov r9d, edx
    r9 = t228;

    // 0x1406ade74: and r9d, ebx
    r9 = t229;

    // 0x1406ade77: lea edi, [rdx + 0x10]
    rdi = t230;

    // 0x1406ade7a: and edi, ebx
    rdi = t231;

    // 0x1406ade7c: mov r10, rdx
    r10 = v8807;

    // 0x1406ade7f: shr r10, 0x18
    r10 = t232;

    // 0x1406ade83: mov r11d, r10d
    r11 = t233;

    // 0x1406ade86: and r11d, ebx
    r11 = t234;

    // 0x1406ade8c: adc r10d, 0
    r10 = t235;

    // 0x1406ade90: and ebx, r10d
    rbx = t236;

    // 0x1406ade93: shl r10, 0x18
    r10 = t237;

    // 0x1406ade97: or rdi, r10
    rdi = t238;

    // 0x1406ade9e: mov r9, rdx
    r9 = v8807;

    // 0x1406adea1: shr r9, 0x30
    r9 = t239;

    // 0x1406adeb2: mov rax, qword ptr [r13]
    rax = v8031;

    // 0x1406adec1: mov rax, qword ptr [r13 + 8]
    rax = v7434;

    // 0x1406adecc: mov rax, qword ptr [r13 + 0x30]
    rax = v7532;

    // 0x1406aded7: mov rax, qword ptr [r13 + 0x50]
    rax = v2054;

    // 0x1406adee2: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x1406adeed: mov r15, qword ptr [r13 + 0xa8]
    r15 = v2315;

    // 0x1406adef4: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x1406adeff: mov rax, qword ptr [r13 + 0xd8]
    rax = v7952;

    // 0x1406adf0d: mov rax, qword ptr [r13 + 0xe0]
    rax = v7960;

    // 0x1406adf1b: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x1406adf29: mov rax, qword ptr [r13 + 0xf0]
    rax = v7984;

    // 0x1406adf34: mov rax, qword ptr [r13 + 0x100]
    rax = v8157;

    // 0x1406adf42: mov rax, qword ptr [r13 + 0x150]
    rax = v2403;

    // 0x1406adf50: mov rax, qword ptr [r13 + 0x170]
    rax = v8424;

    // 0x1406adf60: adc r9w, 0
    r9 = t240;

    // 0x1406adf6f: and rcx, rdi
    rcx = t241;

    // 0x1406adf72: movzx edi, r9w
    rdi = t242;

    // 0x1406adf76: shl rdi, 0x30
    rdi = t243;

    // 0x1406adf7a: or rcx, rdi
    rcx = t244;

    // 0x1406adf84: mov rdi, r10
    rdi = v9330;

    // 0x1406adf87: sub rdi, rcx
    rdi = t245;

    // 0x1406adf8a: imul rdi, rsi
    rdi = v9334;

    // 0x1406adfa1: mov rax, r15
    rax = v9170;

    // 0x1406adfb7: mov rdx, rax
    rdx = v9370;

    // 0x1406adfcb: imul rsi, r12
    rsi = v9410;

    // 0x1406adfee: mov r9, rax
    r9 = v9422;

    // 0x1406adff1: xor r9, rdi
    r9 = v9441;

    // 0x1406adff8: mov rcx, r9
    rcx = v9452;

    // 0x1406adfff: mov rdx, r9
    rdx = v9452;

    // 0x1406ae027: mov rdi, rax
    rdi = v9422;

    // 0x1406ae02a: xor rdi, rsi
    rdi = v9502;

    // 0x1406ae031: mov rcx, rdi
    rcx = v9513;

    // 0x1406ae038: mov r11, rdi
    r11 = v9513;

    // 0x1406ae049: imul rbx, qword ptr [rbp - 8]
    rbx = v9483;

    // 0x1406ae055: mov r8, r12
    r8 = v9557;

    // 0x1406ae05b: mov r13, r8
    r13 = v9561;

    // 0x1406ae092: mov rsi, rdx
    rsi = v9498;

    // 0x1406ae0bb: mov rdi, rax
    rdi = v9422;

    // 0x1406ae0c5: mov rdx, rax
    rdx = v9422;

    // 0x1406ae0c8: xor rdx, r11
    rdx = v9682;

    // 0x1406ae0cf: mov rcx, rdx
    rcx = v9706;

    // 0x1406ae0d6: mov rax, rdx
    rax = v9706;

    // 0x1406ae0dd: shr rax, cl
    rax = v9721;

    // 0x1406ae109: or rcx, r10
    rcx = v9662;

    // 0x1406ae11f: xor rdi, rax
    rdi = v9818;

    // 0x1406ae126: mov rcx, rdi
    rcx = v9827;

    // 0x1406ae12d: mov r10, rdi
    r10 = v9827;

    // 0x1406ae16a: imul r9, rcx
    r9 = v9636;

    // 0x1406ae16e: mov r11, rcx
    r11 = v9917;

    // 0x1406ae18e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9172;

    // 0x1406ae195: mov rdx, rcx
    rdx = v9949;

    // 0x1406ae1b5: mov r13, qword ptr [rbp - 0x30]
    r13 = v8868;

    // 0x1406ae1b9: imul r10, r13
    r10 = v9978;

    // 0x1406ae1c0: imul r9, r13
    r9 = v9930;

    // 0x1406ae1ce: mov rax, rsi
    rax = v9956;

    // 0x1406ae1d1: mov r9, rsi
    r9 = v9956;

    // 0x1406ae22f: imul rdx, r11
    rdx = v10072;

    // 0x1406ae236: imul rdx, r13
    rdx = v10138;

    // 0x1406ae249: imul rcx, r11
    rcx = v10099;

    // 0x1406ae254: imul rcx, r13
    rcx = v10180;

    // 0x1406ae265: mov rsi, rax
    rsi = v10201;

    // 0x1406ae268: mov rax, qword ptr [rbp - 0x80]
    rax = v9263;

    // 0x1406ae28c: sub rdx, rax
    rdx = v10235;

    // 0x1406ae29a: imul rdi, qword ptr [rbp - 8]
    rdi = v10126;

    // 0x1406ae2b6: imul rbx, r11
    rbx = v10310;

    // 0x1406ae2ca: mov r15, r14
    r15 = v8819;

    // 0x1406ae2d4: mov rcx, r9
    rcx = v10043;

    // 0x1406ae2d7: mov r14, qword ptr [rbp - 0x58]
    r14 = v8807;

    // 0x1406ae2db: sub rcx, r14
    rcx = t246;

    // 0x1406ae2de: add rcx, rax
    rcx = t247;

    // 0x1406ae2eb: add r11, rcx
    r11 = t248;

    // 0x1406ae2f8: mov r9, qword ptr [rbp - 0x68]
    r9 = v9157;

    // 0x1406ae2fc: mov rsi, r9
    rsi = v10384;

    // 0x1406ae2ff: xor rsi, rax
    rsi = t249;

    // 0x1406ae302: imul rsi, rax
    rsi = t250;

    // 0x1406ae306: mov rcx, rsi
    rcx = v10395;

    // 0x1406ae309: shr rcx, 0x3c
    rcx = t251;

    // 0x1406ae30d: mov rdx, rsi
    rdx = v10395;

    // 0x1406ae310: shr rdx, 0x20
    rdx = t252;

    // 0x1406ae314: shr rdx, cl
    rdx = t253;

    // 0x1406ae321: mov r8, r9
    r8 = v10384;

    // 0x1406ae324: mov r10, r9
    r10 = v10384;

    // 0x1406ae327: xor r8, rdi
    r8 = t254;

    // 0x1406ae32a: imul r8, rdi
    r8 = t255;

    // 0x1406ae32e: mov rcx, r8
    rcx = v10437;

    // 0x1406ae331: shr rcx, 0x3c
    rcx = t256;

    // 0x1406ae335: mov r9, r8
    r9 = v10437;

    // 0x1406ae338: shr r9, 0x20
    r9 = t257;

    // 0x1406ae33c: shr r9, cl
    r9 = t258;

    // 0x1406ae33f: xor rdx, rsi
    rdx = t259;

    // 0x1406ae342: imul rdx, rax
    rdx = t260;

    // 0x1406ae346: xor r9, r8
    r9 = t261;

    // 0x1406ae349: imul r9, rdi
    r9 = t262;

    // 0x1406ae357: mov rdi, r10
    rdi = v10428;

    // 0x1406ae35a: xor rdi, rsi
    rdi = t263;

    // 0x1406ae35d: imul rdi, rsi
    rdi = t264;

    // 0x1406ae361: mov rcx, rdi
    rcx = v10499;

    // 0x1406ae364: shr rcx, 0x3c
    rcx = t265;

    // 0x1406ae368: mov rax, rdi
    rax = v10499;

    // 0x1406ae36b: shr rax, 0x20
    rax = t266;

    // 0x1406ae36f: shr rax, cl
    rax = t267;

    // 0x1406ae372: xor rax, rdi
    rax = t268;

    // 0x1406ae375: imul rax, rsi
    rax = t269;

    // 0x1406ae379: xor rax, rdx
    rax = t270;

    // 0x1406ae386: mov rdi, r10
    rdi = v10428;

    // 0x1406ae389: xor rdi, rsi
    rdi = t271;

    // 0x1406ae38c: imul rdi, rsi
    rdi = t272;

    // 0x1406ae390: mov rcx, rdi
    rcx = v10557;

    // 0x1406ae393: shr rcx, 0x3c
    rcx = t273;

    // 0x1406ae397: mov r8, rdi
    r8 = v10557;

    // 0x1406ae39a: shr r8, 0x20
    r8 = t274;

    // 0x1406ae39e: shr r8, cl
    r8 = t275;

    // 0x1406ae3ab: xor rcx, rax
    rcx = t276;

    // 0x1406ae3ae: xor r8, rdi
    r8 = t277;

    // 0x1406ae3b1: imul r8, rsi
    r8 = t278;

    // 0x1406ae3b5: xor r8, rdx
    r8 = t279;

    // 0x1406ae3c2: xor rdi, r8
    rdi = t280;

    // 0x1406ae3c5: imul rbx, r13
    rbx = v10322;

    // 0x1406ae3d0: imul r11, r13
    r11 = v10374;

    // 0x1406ae3d4: add r11, r14
    r11 = t281;

    // 0x1406ae3db: xor r9, rdx
    r9 = t282;

    // 0x1406ae3ef: add rax, r9
    rax = t283;

    // 0x1406ae3f4: or rdi, rcx
    rdi = t284;

    // 0x1406ae3f7: sete sil
    rsi = t285;

    // 0x1406ae405: mov r8, r10
    r8 = v10428;

    // 0x1406ae408: xor r8, rdi
    r8 = t286;

    // 0x1406ae40b: imul r8, rdi
    r8 = t287;

    // 0x1406ae40f: mov rcx, r8
    rcx = v10715;

    // 0x1406ae412: shr rcx, 0x3c
    rcx = t288;

    // 0x1406ae416: mov r9, r8
    r9 = v10715;

    // 0x1406ae419: shr r9, 0x20
    r9 = t289;

    // 0x1406ae41d: shr r9, cl
    r9 = t290;

    // 0x1406ae420: xor r9, r8
    r9 = t291;

    // 0x1406ae423: imul r9, rdi
    r9 = t292;

    // 0x1406ae427: xor r9, rdx
    r9 = t293;

    // 0x1406ae43c: sete cl
    rcx = t294;

    // 0x1406ae43f: and ecx, esi
    rcx = t295;

    // 0x1406ae441: mov r11, rcx
    r11 = v10777;

    // 0x1406ae455: mov r10, qword ptr [rbp - 0x60]
    r10 = v9224;

    // 0x1406ae459: mov rdx, r10
    rdx = v10799;

    // 0x1406ae45c: xor rdx, rdi
    rdx = v10797;

    // 0x1406ae463: mov rcx, rdx
    rcx = v10810;

    // 0x1406ae46a: mov rsi, rdx
    rsi = v10810;

    // 0x1406ae481: mov r9, r10
    r9 = v10799;

    // 0x1406ae484: xor r9, r8
    r9 = v10846;

    // 0x1406ae48b: mov rcx, r9
    rcx = v10857;

    // 0x1406ae492: mov rdx, r9
    rdx = v10857;

    // 0x1406ae4b4: mov r8, r10
    r8 = v10799;

    // 0x1406ae4b7: xor r8, rdi
    r8 = v10908;

    // 0x1406ae4be: mov rcx, r8
    rcx = v10919;

    // 0x1406ae4c5: mov r9, r8
    r9 = v10919;

    // 0x1406ae4f3: imul rax, r11
    rax = t296;

    // 0x1406ae4f9: or rdi, rcx
    rdi = v10950;

    // 0x1406ae50a: mov r8, r10
    r8 = v10799;

    // 0x1406ae50d: xor r8, rdi
    r8 = v11004;

    // 0x1406ae514: mov rcx, r8
    rcx = v11015;

    // 0x1406ae51b: mov r9, r8
    r9 = v11015;

    // 0x1406ae546: mov r8, rcx
    r8 = v11076;

    // 0x1406ae55a: mov rdi, r10
    rdi = v10799;

    // 0x1406ae55d: xor rdi, rsi
    rdi = v11096;

    // 0x1406ae564: mov rcx, rdi
    rcx = v11107;

    // 0x1406ae56b: mov r9, rdi
    r9 = v11107;

    // 0x1406ae586: mov rcx, r9
    rcx = v11147;

    // 0x1406ae589: sub rcx, rax
    rcx = t297;

    // 0x1406ae596: add rsi, rcx
    rsi = t298;

    // 0x1406ae599: imul rsi, r8
    rsi = v11177;

    // 0x1406ae59d: add rsi, rax
    rsi = t299;

    // 0x1406ae5aa: mov rdi, r10
    rdi = v10799;

    // 0x1406ae5ad: xor rdi, rdx
    rdi = v11197;

    // 0x1406ae5b4: mov rcx, rdi
    rcx = v11208;

    // 0x1406ae5bb: mov rax, rdi
    rax = v11208;

    // 0x1406ae5cf: mov r9, r10
    r9 = v10799;

    // 0x1406ae5d2: mov r11, r10
    r11 = v10799;

    // 0x1406ae5d5: xor r9, r8
    r9 = v11237;

    // 0x1406ae5dc: mov rcx, r9
    rcx = v11250;

    // 0x1406ae5e3: mov r10, r9
    r10 = v11250;

    // 0x1406ae615: mov r8, r11
    r8 = v11241;

    // 0x1406ae618: xor r8, rdi
    r8 = v11317;

    // 0x1406ae61f: mov rcx, r8
    rcx = v11328;

    // 0x1406ae626: mov r9, r8
    r9 = v11328;

    // 0x1406ae64a: mov r10, qword ptr [rbp - 8]
    r10 = v8887;

    // 0x1406ae662: sub r8, rsi
    r8 = t300;

    // 0x1406ae665: imul r8, rdi
    r8 = v11408;

    // 0x1406ae669: mov rbx, r8
    rbx = v11416;

    // 0x1406ae67c: mov r8, r11
    r8 = v11241;

    // 0x1406ae67f: xor r8, rdi
    r8 = v11431;

    // 0x1406ae686: mov rcx, r8
    rcx = v11442;

    // 0x1406ae68d: mov r9, r8
    r9 = v11442;

    // 0x1406ae69e: mov rdi, r10
    rdi = v11386;

    // 0x1406ae6b9: mov r9, rdx
    r9 = v11515;

    // 0x1406ae6ca: mov r8, r11
    r8 = v11241;

    // 0x1406ae6cd: xor r8, rdi
    r8 = v11521;

    // 0x1406ae6d4: mov rcx, r8
    rcx = v11532;

    // 0x1406ae6db: mov r10, r8
    r10 = v11532;

    // 0x1406ae6e8: mov r12, r9
    r12 = v11561;

    // 0x1406ae700: mov rax, r10
    rax = v11592;

    // 0x1406ae703: sub rax, rsi
    rax = t301;

    // 0x1406ae706: sub rax, rbx
    rax = t302;

    // 0x1406ae713: mov r11, qword ptr [rbp - 0x88]
    r11 = v9422;

    // 0x1406ae71a: xor r11, r9
    r11 = v11628;

    // 0x1406ae721: mov rcx, r11
    rcx = v11639;

    // 0x1406ae728: mov rdx, r11
    rdx = v11639;

    // 0x1406ae73c: add r8, rax
    r8 = t303;

    // 0x1406ae74a: lea rax, [rbx + r8]
    rax = v11420;

    // 0x1406ae755: add rax, rsi
    rax = t304;

    // 0x1406ae762: sub r15, rax
    r15 = t305;

    // 0x1406ae770: imul r15, qword ptr [rbp - 0x10]
    r15 = v11716;

    // 0x1406ae775: sub rdx, rsi
    rdx = t306;

    // 0x1406ae778: sub rdx, rbx
    rdx = t307;

    // 0x1406ae77b: sub rdx, r8
    rdx = v11754;

    // 0x1406ae77e: sub rdx, r15
    rdx = t308;

    // 0x1406ae78b: add r9, rdx
    r9 = t309;

    // 0x1406ae798: mov r10, r14
    r10 = v10354;

    // 0x1406ae79b: mov r11, r14
    r11 = v10354;

    // 0x1406ae79e: xor r11, r12
    r11 = t310;

    // 0x1406ae7a1: imul r11, r12
    r11 = t311;

    // 0x1406ae7a5: mov rcx, r11
    rcx = v11801;

    // 0x1406ae7a8: shr rcx, 0x3c
    rcx = t312;

    // 0x1406ae7ac: mov rdx, r11
    rdx = v11801;

    // 0x1406ae7af: shr rdx, 0x20
    rdx = t313;

    // 0x1406ae7b3: shr rdx, cl
    rdx = t314;

    // 0x1406ae7c0: mov rax, r14
    rax = v10354;

    // 0x1406ae7c3: xor rax, rbx
    rax = t315;

    // 0x1406ae7c6: imul rax, rbx
    rax = t316;

    // 0x1406ae7ca: mov rcx, rax
    rcx = v11841;

    // 0x1406ae7cd: shr rcx, 0x3c
    rcx = t317;

    // 0x1406ae7d1: mov r14, rax
    r14 = v11841;

    // 0x1406ae7d4: shr r14, 0x20
    r14 = t318;

    // 0x1406ae7d8: shr r14, cl
    r14 = t319;

    // 0x1406ae7db: xor rdx, r11
    rdx = t320;

    // 0x1406ae7de: imul rdx, r12
    rdx = t321;

    // 0x1406ae7e2: xor r14, rax
    r14 = t322;

    // 0x1406ae7e5: imul r14, rbx
    r14 = t323;

    // 0x1406ae7e9: mov rax, qword ptr [rbp - 0x38]
    rax = v9928;

    // 0x1406ae7ed: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8868;

    // 0x1406ae7f7: imul r9, rax
    r9 = v11780;

    // 0x1406ae7fb: xor r14, rdx
    r14 = t324;

    // 0x1406ae80d: sete cl
    rcx = t325;

    // 0x1406ae810: mov edi, ecx
    rdi = t326;

    // 0x1406ae81f: mov r14, r10
    r14 = v11790;

    // 0x1406ae822: xor r10, rax
    r10 = t327;

    // 0x1406ae825: imul r10, rax
    r10 = t328;

    // 0x1406ae829: mov rcx, r10
    rcx = v11965;

    // 0x1406ae82c: shr rcx, 0x3c
    rcx = t329;

    // 0x1406ae830: mov r11, r10
    r11 = v11965;

    // 0x1406ae833: shr r11, 0x20
    r11 = t330;

    // 0x1406ae837: shr r11, cl
    r11 = t331;

    // 0x1406ae83a: xor r11, r10
    r11 = t332;

    // 0x1406ae83d: imul r11, rax
    r11 = t333;

    // 0x1406ae841: mov eax, edi
    rax = t326;

    // 0x1406ae843: and eax, ebx
    rax = t334;

    // 0x1406ae845: xor r11, rdx
    r11 = t335;

    // 0x1406ae857: sete bl
    rbx = t336;

    // 0x1406ae864: mov r11, r14
    r11 = v11956;

    // 0x1406ae867: mov rdi, r14
    rdi = v11956;

    // 0x1406ae86a: xor r11, r10
    r11 = t337;

    // 0x1406ae86d: imul r11, r10
    r11 = t338;

    // 0x1406ae871: mov rcx, r11
    rcx = v12054;

    // 0x1406ae874: shr rcx, 0x3c
    rcx = t339;

    // 0x1406ae878: mov r14, r11
    r14 = v12054;

    // 0x1406ae87b: shr r14, 0x20
    r14 = t340;

    // 0x1406ae87f: shr r14, cl
    r14 = t341;

    // 0x1406ae882: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10289;

    // 0x1406ae886: mov r12, qword ptr [rbp - 0x18]
    r12 = v10641;

    // 0x1406ae88a: mov r13, qword ptr [rbp - 0xb8]
    r13 = v10622;

    // 0x1406ae896: xor r14, r11
    r14 = t342;

    // 0x1406ae899: imul r14, r10
    r14 = t343;

    // 0x1406ae89d: xor r14, rdx
    r14 = t344;

    // 0x1406ae8b0: sete r11b
    r11 = t345;

    // 0x1406ae8b4: mov ecx, ebx
    rcx = t346;

    // 0x1406ae8b6: and ecx, r11d
    rcx = t347;

    // 0x1406ae8b9: and ecx, eax
    rcx = t348;

    // 0x1406ae8bb: mov r12, rcx
    r12 = v12149;

    // 0x1406ae8c8: xor rdi, rax
    rdi = t349;

    // 0x1406ae8cb: imul rdi, rax
    rdi = t350;

    // 0x1406ae8cf: mov rcx, rdi
    rcx = v12167;

    // 0x1406ae8d2: shr rcx, 0x3c
    rcx = t351;

    // 0x1406ae8d6: mov r14, rdi
    r14 = v12167;

    // 0x1406ae8d9: shr r14, 0x20
    r14 = t352;

    // 0x1406ae8dd: shr r14, cl
    r14 = t353;

    // 0x1406ae8e0: xor r14, rdi
    r14 = t354;

    // 0x1406ae8e3: imul r14, rax
    r14 = t355;

    // 0x1406ae8e7: xor r14, rdx
    r14 = t356;

    // 0x1406ae8ea: sub r14, rsi
    r14 = t357;

    // 0x1406ae8ed: sub r14, qword ptr [rbp - 0x98]
    r14 = t358;

    // 0x1406ae8f4: sub r14, r8
    r14 = v12222;

    // 0x1406ae8f7: sub r14, r15
    r14 = t359;

    // 0x1406ae8fa: sub r14, r9
    r14 = t360;

    // 0x1406ae907: add rax, r14
    rax = t361;

    // 0x1406ae90a: add rsi, qword ptr [rbp - 0x90]
    rsi = t362;

    // 0x1406ae911: add rsi, qword ptr [rbp - 0xa0]
    rsi = t363;

    // 0x1406ae918: add rsi, r15
    rsi = t364;

    // 0x1406ae91b: add rsi, r9
    rsi = t365;

    // 0x1406ae928: add rcx, rsi
    rcx = t366;

    // 0x1406ae92b: imul rax, r12
    rax = t367;

    // 0x1406ae92f: mov r15, r12
    r15 = v12156;

    // 0x1406ae932: add rcx, rax
    rcx = t368;

    // 0x1406ae935: mov r14, rcx
    r14 = v12312;

    // 0x1406ae93c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v8819;

    // 0x1406ae952: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8917;

    // 0x1406ae956: or rdx, rax
    rdx = v12341;

    // 0x1406ae959: or rdx, qword ptr [rbp - 8]
    rdx = v11561;

    // 0x1406ae96b: mov rsi, qword ptr [rbp - 0x108]
    rsi = v9118;

    // 0x1406ae972: lea rdi, [rsi + rax]
    rdi = t369;

    // 0x1406ae984: imul rdx, rsi
    rdx = t370;

    // 0x1406ae98b: mov r13, r8
    r13 = v12333;

    // 0x1406ae994: mov r9, qword ptr [rbp - 0x78]
    r9 = v10152;

    // 0x1406ae99b: sub rax, rdi
    rax = v12386;

    // 0x1406ae99e: add rdx, rax
    rdx = t371;

    // 0x1406ae9a1: add r9, rax
    r9 = v12430;

    // 0x1406ae9a4: add rax, rsi
    rax = t372;

    // 0x1406ae9a7: mov r10, qword ptr [rbp - 0x10]
    r10 = v10201;

    // 0x1406ae9ab: imul rdx, r10
    rdx = v12438;

    // 0x1406ae9af: sub r9, rdx
    r9 = t373;

    // 0x1406ae9b2: sub rax, rdx
    rax = t374;

    // 0x1406ae9b5: add rdx, rdi
    rdx = v12464;

    // 0x1406ae9b8: mov r8, qword ptr [rbp - 0x38]
    r8 = v11896;

    // 0x1406ae9bc: imul r9, r8
    r9 = v12468;

    // 0x1406ae9c0: sub rax, r9
    rax = t375;

    // 0x1406ae9c3: add rdx, r9
    rdx = t376;

    // 0x1406ae9d0: add rcx, rdx
    rcx = t377;

    // 0x1406ae9d3: imul rax, r12
    rax = t378;

    // 0x1406ae9d7: add rcx, rax
    rcx = t379;

    // 0x1406ae9da: mov r12, qword ptr [rbp - 0xb0]
    r12 = v8757;

    // 0x1406ae9f4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9157;

    // 0x1406ae9f8: and rax, rsi
    rax = t380;

    // 0x1406ae9fb: add rax, rax
    rax = t381;

    // 0x1406aea08: add rcx, rsi
    rcx = t382;

    // 0x1406aea0b: mov rdx, rcx
    rdx = v12581;

    // 0x1406aea0e: sub rcx, rax
    rcx = t383;

    // 0x1406aea1b: mov r9, rsi
    r9 = v12562;

    // 0x1406aea1e: and r9, r14
    r9 = t384;

    // 0x1406aea21: and rdx, r14
    rdx = t385;

    // 0x1406aea24: mov rax, rsi
    rax = v12562;

    // 0x1406aea27: shr rax, 0x26
    rax = t386;

    // 0x1406aea2b: shr rsi, 0x25
    rsi = t387;

    // 0x1406aea2f: and esi, 0x3ca1a4d
    rsi = t388;

    // 0x1406aea38: adc eax, 0
    rax = t389;

    // 0x1406aea3b: and rcx, r14
    rcx = t390;

    // 0x1406aea41: sbb eax, esi
    rax = t391;

    // 0x1406aea43: add eax, 0x3e50d26
    rax = t392;

    // 0x1406aea48: shl rax, 0x26
    rax = t393;

    // 0x1406aea4c: or rax, rcx
    rax = t394;

    // 0x1406aea4f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9891;

    // 0x1406aea56: or rcx, qword ptr [rbp - 0xf8]
    rcx = v9780;

    // 0x1406aea5d: mov rdi, qword ptr [rbp - 0x158]
    rdi = v8838;

    // 0x1406aea68: or rdi, r15
    rdi = v12310;

    // 0x1406aea6b: mov rsi, qword ptr [rbp - 0x100]
    rsi = v9669;

    // 0x1406aea72: or rsi, rdi
    rsi = v12727;

    // 0x1406aea75: or rsi, rcx
    rsi = v12736;

    // 0x1406aea78: mov rcx, qword ptr [rbp - 0x130]
    rcx = v9131;

    // 0x1406aea7f: sub rcx, rax
    rcx = t395;

    // 0x1406aea82: imul rcx, rsi
    rcx = t396;

    // 0x1406aea86: add rcx, rax
    rcx = t397;

    // 0x1406aea8e: mov r9, r10
    r9 = v12462;

    // 0x1406aea91: or r9, r15
    r9 = t398;

    // 0x1406aea94: or r9, qword ptr [rbp - 0x40]
    r9 = v12785;

    // 0x1406aea98: or r9, r8
    r9 = t399;

    // 0x1406aea9b: mov r15, r8
    r15 = v12492;

    // 0x1406aeaa8: imul rax, r9
    rax = t400;

    // 0x1406aeab6: add rcx, rax
    rcx = t401;

    // 0x1406aeab9: imul rcx, qword ptr [rbp - 0x140]
    rcx = t402;

    // 0x1406aeac6: and ebx, dword ptr [rbp - 0x44]
    rbx = t403;

    // 0x1406aeac9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8868;

    // 0x1406aeacd: and r11d, ecx
    r11 = t404;

    // 0x1406aead0: and ebx, r11d
    rbx = t405;

    // 0x1406aead3: mov r11, r13
    r11 = v12404;

    // 0x1406aeadb: or ebx, eax
    rbx = t406;

    // 0x1406aeae3: or ecx, ebx
    rcx = t407;

    // 0x1406aeae5: mov rbx, qword ptr [rbp - 0x148]
    rbx = v9198;

    // 0x1406aeaec: mov r10, rbx
    r10 = v12906;

    // 0x1406aeaf3: mov r13, qword ptr [rbp - 0x150]
    r13 = v9185;

    // 0x1406aeafa: mov rax, r13
    rax = v12914;

    // 0x1406aeb00: mov rcx, rdx
    rcx = v12919;

    // 0x1406aeb03: or rcx, r10
    rcx = v12910;

    // 0x1406aeb25: add rdx, r10
    rdx = v12940;

    // 0x1406aeb28: add rdx, rcx
    rdx = v12934;

    // 0x1406aeb2b: add rax, r13
    rax = v12914;

    // 0x1406aeb41: mov r8, qword ptr [rbp - 0x78]
    r8 = v10152;

    // 0x1406aeb45: mov rax, r8
    rax = v13003;

    // 0x1406aeb59: mov rcx, r8
    rcx = v13003;

    // 0x1406aeb63: or rcx, rax
    rcx = v13050;

    // 0x1406aeb66: mov rax, qword ptr [rbp - 0x160]
    rax = v9211;

    // 0x1406aeb6d: sub rax, rcx
    rax = v13064;

    // 0x1406aeb70: imul rax, rsi
    rax = t408;

    // 0x1406aeb74: add rax, rcx
    rax = v13074;

    // 0x1406aeb89: add rax, qword ptr [rbp - 0x60]
    rax = v13097;

    // 0x1406aeb97: mov r14, qword ptr [rbp - 0x70]
    r14 = v9172;

    // 0x1406aeba2: imul rax, r9
    rax = t409;

    // 0x1406aebc1: add rdx, rax
    rdx = t410;

    // 0x1406aebcc: mov rcx, qword ptr [rbp - 0x168]
    rcx = v9237;

    // 0x1406aebd3: sub rcx, qword ptr [rbp - 0x128]
    rcx = t411;

    // 0x1406aebe4: add rax, rcx
    rax = t412;

    // 0x1406aebe7: imul rax, rsi
    rax = t413;

    // 0x1406aebeb: add rax, qword ptr [rbp - 0x138]
    rax = t414;

    // 0x1406aebfa: or rdi, qword ptr [rbp - 0x18]
    rdi = v12727;

    // 0x1406aebfe: or rdi, r15
    rdi = t415;

    // 0x1406aec0b: imul rax, rdi
    rax = t416;

    // 0x1406aec19: add rcx, rax
    rcx = t417;

    // 0x1406aec1c: imul rcx, qword ptr [rbp - 0x170]
    rcx = t418;

    // 0x1406aec2c: mov rax, r11
    rax = v12865;

    // 0x1406aec33: mov rcx, rax
    rcx = v13259;

    // 0x1406aec36: mov r8, qword ptr [rbp - 0x58]
    r8 = v8807;

    // 0x1406aec3a: mov rax, r8
    rax = v13269;

    // 0x1406aec3d: and rax, 0xffffffffffffff00
    rax = t419;

    // 0x1406aec47: or r9, rax
    r9 = t420;

    // 0x1406aec54: mov r13, qword ptr [rbp - 0x88]
    r13 = v9422;

    // 0x1406aec5b: mov rdi, r13
    rdi = v13291;

    // 0x1406aec5e: xor rdi, rsi
    rdi = v13289;

    // 0x1406aec65: mov rcx, rdi
    rcx = v13302;

    // 0x1406aec6c: mov r10, rdi
    r10 = v13302;

    // 0x1406aec73: shr r10, cl
    r10 = v13317;

    // 0x1406aec80: imul rdx, r9
    rdx = t421;

    // 0x1406aec8e: xor r13, r9
    r13 = v13337;

    // 0x1406aec95: mov rcx, r13
    rcx = v13346;

    // 0x1406aec9c: mov rbx, r13
    rbx = v13346;

    // 0x1406aeca3: shr rbx, cl
    rbx = v13361;

    // 0x1406aecb6: mov rsi, r8
    rsi = v13269;

    // 0x1406aecb9: sub rdx, r8
    rdx = t422;

    // 0x1406aecbc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10201;

    // 0x1406aecc0: imul rdx, rdi
    rdx = v13406;

    // 0x1406aecd0: sub rax, r8
    rax = t423;

    // 0x1406aecd3: sub rax, rdx
    rax = t424;

    // 0x1406aecd6: add rax, rcx
    rax = t425;

    // 0x1406aecd9: imul rax, r15
    rax = v13453;

    // 0x1406aecdd: add rax, rdx
    rax = t426;

    // 0x1406aece0: add rsi, rax
    rsi = t427;

    // 0x1406aece3: neg rax
    rax = t428;

    // 0x1406aece6: mov r11, qword ptr [rbp - 0x20]
    r11 = v12310;

    // 0x1406aecea: imul rax, r11
    rax = t429;

    // 0x1406aecee: add rax, rsi
    rax = t430;

    // 0x1406aed0b: add rax, qword ptr [rbp - 0x80]
    rax = v9263;

    // 0x1406aed0f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v10258;

    // 0x1406aed1a: add rax, rcx
    rax = v13530;

    // 0x1406aed1d: mov rdx, rcx
    rdx = v13530;

    // 0x1406aed20: mov rcx, qword ptr [rbp - 0x120]
    rcx = v10235;

    // 0x1406aed27: sub rcx, rdx
    rcx = v13544;

    // 0x1406aed2e: add rcx, rax
    rcx = v13534;

    // 0x1406aed43: add rax, qword ptr [rbp - 0xf0]
    rax = t431;

    // 0x1406aed4a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v10777;

    // 0x1406aed51: imul rax, rsi
    rax = t432;

    // 0x1406aed55: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v11147;

    // 0x1406aed5c: sub rdx, rax
    rdx = t433;

    // 0x1406aed69: add rcx, rdx
    rcx = t434;

    // 0x1406aed6c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v11076;

    // 0x1406aed73: imul rcx, r8
    rcx = v13605;

    // 0x1406aed77: add rcx, rax
    rcx = t435;

    // 0x1406aed84: sub rax, rcx
    rax = t436;

    // 0x1406aed87: mov r9, qword ptr [rbp - 0xc8]
    r9 = v11388;

    // 0x1406aed8e: imul rax, r9
    rax = v13629;

    // 0x1406aed92: add rax, rcx
    rax = t437;

    // 0x1406aed95: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v11592;

    // 0x1406aed9c: sub rdx, rax
    rdx = t438;

    // 0x1406aeda9: add rcx, rdx
    rcx = t439;

    // 0x1406aedac: mov r10, qword ptr [rbp - 8]
    r10 = v11561;

    // 0x1406aedb4: add rcx, rax
    rcx = v13643;

    // 0x1406aedc1: sub rax, rcx
    rax = t440;

    // 0x1406aedc4: add rcx, qword ptr [rbp - 0x90]
    rcx = t441;

    // 0x1406aedd5: add rdx, rcx
    rdx = t442;

    // 0x1406aedd8: imul rax, rdi
    rax = v13687;

    // 0x1406aeddc: add rdx, rax
    rdx = t443;

    // 0x1406aede7: mov rcx, r8
    rcx = v13613;

    // 0x1406aedea: or rcx, rsi
    rcx = t444;

    // 0x1406aedf7: imul rax, rcx
    rax = t445;

    // 0x1406aedfb: or r10, r9
    r10 = v13637;

    // 0x1406aee08: imul rdx, rcx
    rdx = t446;

    // 0x1406aee16: add rcx, rdx
    rcx = t447;

    // 0x1406aee19: imul rcx, r10
    rcx = v13766;

    // 0x1406aee1d: sub rdx, rcx
    rdx = t448;

    // 0x1406aee2a: add rsi, rdx
    rsi = t449;

    // 0x1406aee2d: imul rsi, rdi
    rsi = v13788;

    // 0x1406aee31: sub rdx, rsi
    rdx = t450;

    // 0x1406aee3e: add rdi, rdx
    rdi = t451;

    // 0x1406aee41: imul rdi, r15
    rdi = v13810;

    // 0x1406aee45: sub rdx, rdi
    rdx = t452;

    // 0x1406aee52: add r9, rdx
    r9 = t453;

    // 0x1406aee55: imul r9, r11
    r9 = t454;

    // 0x1406aee59: add rax, r14
    rax = t455;

    // 0x1406aee5c: add rax, rcx
    rax = t456;

    // 0x1406aee5f: add rax, rsi
    rax = t457;

    // 0x1406aee62: add rax, rdi
    rax = t458;

    // 0x1406aee65: add rax, r9
    rax = t459;

    // 0x1406aee72: add rcx, rax
    rcx = t460;

    // 0x1406aee75: add rcx, qword ptr [rbp - 0x28]
    rcx = t461;

    // 0x1406aee80: pop rbp
    rbp = v8767;

    // 0x140432358: mov rsp, r12
    rsp = v12536;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12528;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12764;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12824;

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
    r9 = v13078;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13143;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13186;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13235;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13495;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13558;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13934;

    // 0x14014ff7b: mov rax, rcx
    rax = v13928;

    // 0x14014ff88: mov r10, rsi
    r10 = v14062;

    // 0x14014ff8b: imul r10, r8
    r10 = t462;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14070;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t463;

    // 0x14014ff96: mov rcx, r10
    rcx = v14070;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t464;

    // 0x14014ff9d: shr rbx, cl
    rbx = t465;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13984;

    // 0x14014ffa3: xor rbx, r10
    rbx = t466;

    // 0x14014ffa6: imul rbx, r8
    rbx = t467;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t468;

    // 0x14014ffad: shl rax, 0x30
    rax = t469;

    // 0x14014ffb1: or rax, r9
    rax = t470;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t471;

    // 0x14014ffc9: neg rcx
    rcx = t472;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t473;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t474;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t475;

    // 0x14014fff8: imul rdx, rbx
    rdx = t476;

    // 0x140150003: sub r9, rdx
    r9 = t477;

    // 0x140150006: mov rdx, rax
    rdx = v14126;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t478;
    *(uint8_t*)0x7fff001fee4e = t479;
    *(uint8_t*)0x7fff001fee4d = t480;
    *(uint8_t*)0x7fff001fee4c = t481;
    *(uint8_t*)0x7fff001fee4b = t482;
    *(uint8_t*)0x7fff001fee4a = t483;
    *(uint8_t*)0x7fff001fee49 = t484;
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
    *(uint8_t*)0x7fff001fee77 = t485;
    *(uint8_t*)0x7fff001fee76 = t486;
    *(uint8_t*)0x7fff001fee75 = t487;
    *(uint8_t*)0x7fff001fee74 = t488;
    *(uint8_t*)0x7fff001fee73 = t489;
    *(uint8_t*)0x7fff001fee72 = t490;
    *(uint8_t*)0x7fff001fee71 = t491;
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
    *(uint8_t*)0x7fff001fee97 = t492;
    *(uint8_t*)0x7fff001fee96 = t493;
    *(uint8_t*)0x7fff001fee95 = t494;
    *(uint8_t*)0x7fff001fee94 = t495;
    *(uint8_t*)0x7fff001fee93 = t496;
    *(uint8_t*)0x7fff001fee92 = t497;
    *(uint8_t*)0x7fff001fee91 = t498;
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
    *(uint8_t*)0x7fff001feecf = t499;
    *(uint8_t*)0x7fff001feece = t500;
    *(uint8_t*)0x7fff001feecd = t501;
    *(uint8_t*)0x7fff001feecc = t502;
    *(uint8_t*)0x7fff001feecb = t503;
    *(uint8_t*)0x7fff001feeca = t504;
    *(uint8_t*)0x7fff001feec9 = t505;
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
    *(uint8_t*)0x7fff001fee27 = t506;
    *(uint8_t*)0x7fff001fee26 = t507;
    *(uint8_t*)0x7fff001fee25 = t508;
    *(uint8_t*)0x7fff001fee24 = t509;
    *(uint8_t*)0x7fff001fee23 = t510;
    *(uint8_t*)0x7fff001fee22 = t511;
    *(uint8_t*)0x7fff001fee21 = t512;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t513;
    *(uint8_t*)0x7fff001fef2e = t514;
    *(uint8_t*)0x7fff001fef2d = t515;
    *(uint8_t*)0x7fff001fef2c = t516;
    *(uint8_t*)0x7fff001fef2b = t517;
    *(uint8_t*)0x7fff001fef2a = t518;
    *(uint8_t*)0x7fff001fef29 = t519;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t520;
    *(uint8_t*)0x7fff001fef3e = t521;
    *(uint8_t*)0x7fff001fef3d = t522;
    *(uint8_t*)0x7fff001fef3c = t523;
    *(uint8_t*)0x7fff001fef3b = t524;
    *(uint8_t*)0x7fff001fef3a = t525;
    *(uint8_t*)0x7fff001fef39 = t526;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t527;
    *(uint8_t*)0x7fff001fef46 = t528;
    *(uint8_t*)0x7fff001fef45 = t529;
    *(uint8_t*)0x7fff001fef44 = t530;
    *(uint8_t*)0x7fff001fef43 = t531;
    *(uint8_t*)0x7fff001fef42 = t532;
    *(uint8_t*)0x7fff001fef41 = t533;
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
    *(uint8_t*)0x7fff001fef67 = t534;
    *(uint8_t*)0x7fff001fef66 = t535;
    *(uint8_t*)0x7fff001fef65 = t536;
    *(uint8_t*)0x7fff001fef64 = t537;
    *(uint8_t*)0x7fff001fef63 = t538;
    *(uint8_t*)0x7fff001fef62 = t539;
    *(uint8_t*)0x7fff001fef61 = t540;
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
    *(uint8_t*)0x7fff001fef97 = t541;
    *(uint8_t*)0x7fff001fef96 = t542;
    *(uint8_t*)0x7fff001fef95 = t543;
    *(uint8_t*)0x7fff001fef94 = t544;
    *(uint8_t*)0x7fff001fef93 = t545;
    *(uint8_t*)0x7fff001fef92 = t546;
    *(uint8_t*)0x7fff001fef91 = t547;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t548;
    *(uint8_t*)0x7fff001fef9e = t549;
    *(uint8_t*)0x7fff001fef9d = t550;
    *(uint8_t*)0x7fff001fef9c = t551;
    *(uint8_t*)0x7fff001fef9b = t552;
    *(uint8_t*)0x7fff001fef9a = t553;
    *(uint8_t*)0x7fff001fef99 = t554;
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
    *(uint8_t*)0x7fff001fefb7 = t555;
    *(uint8_t*)0x7fff001fefb6 = t556;
    *(uint8_t*)0x7fff001fefb5 = t557;
    *(uint8_t*)0x7fff001fefb4 = t558;
    *(uint8_t*)0x7fff001fefb3 = t559;
    *(uint8_t*)0x7fff001fefb2 = t560;
    *(uint8_t*)0x7fff001fefb1 = t561;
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

    // 0x1403fdc90: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14125c4f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14125c507: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14125c51c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1408ccb21: push rbp
    *(uint8_t*)0x7fff001fee37 = t534;
    *(uint8_t*)0x7fff001fee36 = t535;
    *(uint8_t*)0x7fff001fee35 = t536;
    *(uint8_t*)0x7fff001fee34 = t537;
    *(uint8_t*)0x7fff001fee33 = t538;
    *(uint8_t*)0x7fff001fee32 = t539;
    *(uint8_t*)0x7fff001fee31 = t540;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408ccb53: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xce93f5971796e775;

    // 0x1408ccb66: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xce93f5971796e776;

    // 0x1408ccb97: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v2851;

    // 0x1408ccbb1: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v2920;

    // 0x1408ccbc7: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v2947;

    // 0x1408ccbd5: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v2966;

    // 0x1408ccbe9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6347f4867b5bbb3c;

    // 0x1408ccbf0: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3004;

    // 0x1408ccc0e: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t562;
    *(uint8_t*)0x7fff001fedf6 = t563;
    *(uint8_t*)0x7fff001fedf5 = t564;
    *(uint8_t*)0x7fff001fedf4 = t565;
    *(uint8_t*)0x7fff001fedf3 = t566;
    *(uint8_t*)0x7fff001fedf2 = t567;
    *(uint8_t*)0x7fff001fedf1 = t568;
    *(uint64_t*)0x7fff001fedf0 = v3025;

    // 0x1408ccc17: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t569;
    *(uint8_t*)0x7fff001fedd6 = t570;
    *(uint8_t*)0x7fff001fedd5 = t571;
    *(uint8_t*)0x7fff001fedd4 = t572;
    *(uint8_t*)0x7fff001fedd3 = t573;
    *(uint8_t*)0x7fff001fedd2 = t574;
    *(uint8_t*)0x7fff001fedd1 = t575;
    *(uint64_t*)0x7fff001fedd0 = v3038;

    // 0x1408ccc20: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t576;
    *(uint8_t*)0x7fff001fee16 = t577;
    *(uint8_t*)0x7fff001fee15 = t578;
    *(uint8_t*)0x7fff001fee14 = t579;
    *(uint8_t*)0x7fff001fee13 = t580;
    *(uint8_t*)0x7fff001fee12 = t581;
    *(uint8_t*)0x7fff001fee11 = t582;
    *(uint64_t*)0x7fff001fee10 = v3051;

    // 0x1408ccc2c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t583;
    *(uint8_t*)0x7fff001fecf6 = t584;
    *(uint8_t*)0x7fff001fecf5 = t585;
    *(uint8_t*)0x7fff001fecf4 = t586;
    *(uint8_t*)0x7fff001fecf3 = t587;
    *(uint8_t*)0x7fff001fecf2 = t588;
    *(uint8_t*)0x7fff001fecf1 = t589;
    *(uint64_t*)0x7fff001fecf0 = v3064;

    // 0x1408ccc3b: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3077;

    // 0x1408ccc4a: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3090;

    // 0x1408ccc59: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v3103;

    // 0x1408ccc68: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3116;

    // 0x1408ccc77: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t590;
    *(uint8_t*)0x7fff001fecae = t591;
    *(uint8_t*)0x7fff001fecad = t592;
    *(uint8_t*)0x7fff001fecac = t593;
    *(uint8_t*)0x7fff001fecab = t594;
    *(uint8_t*)0x7fff001fecaa = t595;
    *(uint8_t*)0x7fff001feca9 = t596;
    *(uint64_t*)0x7fff001feca8 = v3129;

    // 0x1408ccc86: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t597;
    *(uint8_t*)0x7fff001fedb6 = t598;
    *(uint8_t*)0x7fff001fedb5 = t599;
    *(uint8_t*)0x7fff001fedb4 = t600;
    *(uint8_t*)0x7fff001fedb3 = t601;
    *(uint8_t*)0x7fff001fedb2 = t602;
    *(uint8_t*)0x7fff001fedb1 = t603;
    *(uint64_t*)0x7fff001fedb0 = v3142;

    // 0x1408ccc92: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v3155;

    // 0x1408ccca3: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint8_t*)0x7fff001ff188 = 0x0;
    *(uint128_t*)0x7fff001ff180 = 0x0;

    // 0x1408cccd3: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3230;

    // 0x1408ccd0a: cmp rax, rdx
    *(bytes<0>*)<sym> = v3262;

    // 0x1408ccd0d: adc esi, r14d
    *(bytes<0>*)<sym> = t604;

    // 0x1408ccd27: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2857;

    // 0x1408ccd50: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x7ae0f1a9cfa4ad31;

    // 0x1408ccd68: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x7ae0f1a9cfa4ad32;

    // 0x1408ccd6f: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3408;

    // 0x1408ccda4: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x1408cce16: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3596;

    // 0x1408cce1a: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3542;

    // 0x1408cce31: cmp r11, rax
    *(bytes<0>*)<sym> = v3643;

    // 0x1408cce34: adc ecx, r14d
    *(bytes<0>*)<sym> = t605;

    // 0x1408cce5d: lea r13d, [r9 + rax]
    *(bytes<0>*)<sym> = t606;

    // 0x1408cce74: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3522;

    // 0x1408cce78: mov qword ptr [rbp - 0x138], r11
    *(uint64_t*)0x7fff001fecf8 = v3739;

    // 0x1408cce84: mov r11d, ebx
    *(bytes<0>*)<sym> = t607;

    // 0x1408cce87: and r11d, esi
    *(bytes<0>*)<sym> = t608;

    // 0x1408cce8a: and ecx, esi
    *(bytes<0>*)<sym> = t609;

    // 0x1408cce8c: and r13d, esi
    *(bytes<0>*)<sym> = t609;

    // 0x1408cce95: mov eax, ebx
    *(bytes<0>*)<sym> = t607;

    // 0x1408cce9a: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = t610;
    *(uint8_t*)0x7fff001fecd6 = t611;
    *(uint8_t*)0x7fff001fecd5 = t612;
    *(uint8_t*)0x7fff001fecd4 = t613;
    *(uint8_t*)0x7fff001fecd3 = t614;
    *(uint8_t*)0x7fff001fecd2 = t615;
    *(uint8_t*)0x7fff001fecd1 = t616;
    *(uint64_t*)0x7fff001fecd0 = v3719;

    // 0x1408ccea1: shr eax, 0xf
    *(bytes<0>*)<sym> = t617;

    // 0x1408ccea8: and eax, esi
    *(bytes<0>*)<sym> = t618;

    // 0x1408cceaa: mov qword ptr [rbp - 0x148], r12
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x1408cceba: cmp r11w, cx
    *(bytes<0>*)<sym> = t619;

    // 0x1408ccec4: cmp r13w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408ccecc: add r15d, ebx
    *(bytes<0>*)<sym> = t620;

    // 0x1408cced2: and ecx, esi
    *(bytes<0>*)<sym> = t621;

    // 0x1408cceda: and esi, r15d
    *(bytes<0>*)<sym> = t622;

    // 0x1408ccedd: shl r15d, 0xf
    *(bytes<0>*)<sym> = t623;

    // 0x1408ccee1: or r15d, r13d
    *(bytes<0>*)<sym> = t624;

    // 0x1408ccee8: mov r13d, edi
    *(bytes<0>*)<sym> = t625;

    // 0x1408cceeb: shr r13d, 0x1e
    *(bytes<0>*)<sym> = t626;

    // 0x1408ccef3: cmp ax, cx
    *(bytes<0>*)<sym> = t627;

    // 0x1408ccef9: add edx, ebx
    *(bytes<0>*)<sym> = t628;

    // 0x1408ccefb: test edx, 0x7fff
    *(bytes<0>*)<sym> = t629;

    // 0x1408ccf08: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408ccf14: test r12d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408ccf30: movzx eax, r13b
    *(bytes<0>*)<sym> = t630;
    *(bytes<0>*)<sym> = t631;

    // 0x1408ccf34: shl eax, 0x1e
    *(bytes<0>*)<sym> = t632;

    // 0x1408ccf37: and r15d, 0x3fffffff
    *(bytes<0>*)<sym> = t633;

    // 0x1408ccf3e: or r15d, eax
    *(bytes<0>*)<sym> = t634;

    // 0x1408ccf41: mov dword ptr [rbp - 0x90], r15d
    *(uint8_t*)0x7fff001feda3 = t635;
    *(uint8_t*)0x7fff001feda2 = t636;
    *(uint8_t*)0x7fff001feda1 = t637;
    *(uint32_t*)0x7fff001feda0 = v4120;

    // 0x1408ccf58: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4141;

    // 0x1408ccffa: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t638;
    *(uint8_t*)0x7fff001fedee = t639;
    *(uint8_t*)0x7fff001feded = t640;
    *(uint8_t*)0x7fff001fedec = t641;
    *(uint8_t*)0x7fff001fedeb = t642;
    *(uint8_t*)0x7fff001fedea = t643;
    *(uint8_t*)0x7fff001fede9 = t644;
    *(uint64_t*)0x7fff001fede8 = v4189;

    // 0x1408cd02d: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t645;
    *(uint8_t*)0x7fff001fed46 = t646;
    *(uint8_t*)0x7fff001fed45 = t647;
    *(uint8_t*)0x7fff001fed44 = t648;
    *(uint8_t*)0x7fff001fed43 = t649;
    *(uint8_t*)0x7fff001fed42 = t650;
    *(uint8_t*)0x7fff001fed41 = t651;
    *(uint64_t*)0x7fff001fed40 = v4295;

    // 0x1408cd057: mov dword ptr [rbp - 0x98], esi
    *(uint32_t*)0x7fff001fed98 = t652;

    // 0x1408cd096: cmp r11, rcx
    *(bytes<0>*)<sym> = t653;

    // 0x1408cd0a1: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9c = t654;
    *(uint32_t*)0x7fff001fed9c = t655;

    // 0x1408cd0a7: mov edx, esi
    *(bytes<0>*)<sym> = t652;

    // 0x1408cd0a9: and edx, ecx
    *(bytes<0>*)<sym> = t656;

    // 0x1408cd0ae: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t657;
    *(uint8_t*)0x7fff001fee26 = t658;
    *(uint8_t*)0x7fff001fee25 = t659;
    *(uint8_t*)0x7fff001fee24 = t660;
    *(uint8_t*)0x7fff001fee23 = t661;
    *(uint8_t*)0x7fff001fee22 = t662;
    *(uint8_t*)0x7fff001fee21 = t663;
    *(uint64_t*)0x7fff001fee20 = v4524;

    // 0x1408cd11c: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v4662;

    // 0x1408cd135: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v4679;

    // 0x1408cd14f: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v4137;

    // 0x1408cd178: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408cd17f: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v4768;

    // 0x1408cd1c2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408cd209: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408cd214: mov dword ptr [rbp - 0x8c], eax
    *(uint32_t*)0x7fff001feda4 = 0x1;

    // 0x1408cd21f: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4947;

    // 0x1408cd2b1: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede3 = 0x80;
    *(uint8_t*)0x7fff001fede2 = 0xae;
    *(uint8_t*)0x7fff001fede1 = 0x14;
    *(uint64_t*)0x7fff001fede0 = v5139;

    // 0x1408cd346: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v5308;

    // 0x1408cd383: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v5382;

    // 0x1408cd3dd: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5493;

    // 0x1408cd40a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t664;
    *(uint8_t*)0x7fff001fed16 = t665;
    *(uint8_t*)0x7fff001fed15 = t666;
    *(uint8_t*)0x7fff001fed14 = t667;
    *(uint8_t*)0x7fff001fed13 = t668;
    *(uint8_t*)0x7fff001fed12 = t669;
    *(uint8_t*)0x7fff001fed11 = t670;
    *(uint64_t*)0x7fff001fed10 = v5543;

    // 0x1408cd414: mov dword ptr [rbp - 0x88], ebx
    *(uint32_t*)0x7fff001feda8 = t671;

    // 0x1408cd456: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t672;
    *(uint8_t*)0x7fff001fed1e = t673;
    *(uint8_t*)0x7fff001fed1d = t674;
    *(uint8_t*)0x7fff001fed1c = t675;
    *(uint8_t*)0x7fff001fed1b = t676;
    *(uint8_t*)0x7fff001fed1a = t677;
    *(uint8_t*)0x7fff001fed19 = t678;
    *(uint64_t*)0x7fff001fed18 = v5630;

    // 0x1408cd461: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = t679;
    *(uint8_t*)0x7fff001fee2f = t679;

    // 0x1408cd494: mov edx, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x1408cd4ae: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t680;
    *(uint8_t*)0x7fff001fed3e = t681;
    *(uint8_t*)0x7fff001fed3d = t682;
    *(uint8_t*)0x7fff001fed3c = t683;
    *(uint8_t*)0x7fff001fed3b = t684;
    *(uint8_t*)0x7fff001fed3a = t685;
    *(uint8_t*)0x7fff001fed39 = t686;
    *(uint64_t*)0x7fff001fed38 = v5740;

    // 0x1408cd4b9: mov ebx, esi
    *(bytes<0>*)<sym> = t687;

    // 0x1408cd4bb: mov dword ptr [rbp - 0x84], esi
    *(uint8_t*)0x7fff001fedac = t688;
    *(uint32_t*)0x7fff001fedac = t687;

    // 0x1408cd517: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5860;

    // 0x1408cd5dc: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6094;

    // 0x1408cd5f8: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v5812;

    // 0x1408cd630: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x377a137c9358d8dd;

    // 0x1408cd668: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v6268;

    // 0x1408cd68f: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v6316;

    // 0x1408cd7bb: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t689;
    *(uint8_t*)0x7fff001fedee = t690;
    *(uint8_t*)0x7fff001feded = t691;
    *(uint8_t*)0x7fff001fedec = t692;
    *(uint8_t*)0x7fff001fedeb = t693;
    *(uint8_t*)0x7fff001fedea = t694;
    *(uint8_t*)0x7fff001fede9 = t695;
    *(uint64_t*)0x7fff001fede8 = v6668;

    // 0x1408cd7e5: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6734;

    // 0x1408cd80d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6792;

    // 0x1408cd824: mov edx, r9d
    *(bytes<0>*)<sym> = t696;

    // 0x1408cd827: and edx, edi
    *(bytes<0>*)<sym> = t697;

    // 0x1408cd829: mov eax, r9d
    *(bytes<0>*)<sym> = t696;

    // 0x1408cd82c: and eax, 0x1f5ff
    *(bytes<0>*)<sym> = t698;

    // 0x1408cd831: add eax, eax
    *(bytes<0>*)<sym> = t699;

    // 0x1408cd833: lea r8d, [r9 - 0x7e0a01]
    *(bytes<0>*)<sym> = t700;

    // 0x1408cd83a: and r8d, edi
    *(bytes<0>*)<sym> = t701;

    // 0x1408cd83d: neg eax
    *(bytes<0>*)<sym> = t702;

    // 0x1408cd83f: add eax, r9d
    *(bytes<0>*)<sym> = t703;

    // 0x1408cd842: add eax, 0xff81f5ff
    *(bytes<0>*)<sym> = t704;

    // 0x1408cd847: and eax, edi
    *(bytes<0>*)<sym> = t705;

    // 0x1408cd850: mov esi, ecx
    *(bytes<0>*)<sym> = t706;

    // 0x1408cd852: and esi, edi
    *(bytes<0>*)<sym> = t707;

    // 0x1408cd85b: and ebx, 0x5b3407
    *(bytes<0>*)<sym> = t708;

    // 0x1408cd864: cmp eax, r8d
    *(bytes<0>*)<sym> = t709;

    // 0x1408cd880: mov dword ptr [r14 + r13], r11d
    *(uint8_t*)0x7fff001fed63 = t635;
    *(uint8_t*)0x7fff001fed62 = t636;
    *(uint8_t*)0x7fff001fed61 = t637;
    *(uint32_t*)0x7fff001fed60 = v4120;

    // 0x1408cd884: cmp r8d, edx
    *(bytes<0>*)<sym> = t710;

    // 0x1408cd887: adc ecx, 0xffad9a03
    *(bytes<0>*)<sym> = t711;

    // 0x1408cd88f: sub edx, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x1408cd891: sub edx, r12d
    *(bytes<0>*)<sym> = t713;

    // 0x1408cd89e: and r8d, edi
    *(bytes<0>*)<sym> = t714;

    // 0x1408cd8a1: and ecx, edi
    *(bytes<0>*)<sym> = t715;

    // 0x1408cd8ae: and r9d, 0x1fa53
    *(bytes<0>*)<sym> = t716;

    // 0x1408cd8b7: cmp r8d, ecx
    *(bytes<0>*)<sym> = t717;

    // 0x1408cd8cc: mov qword ptr [r8 + r13], r10
    *(uint64_t*)0x7fff001fed60 = v7082;

    // 0x1408cd8d0: add ebx, r12d
    *(bytes<0>*)<sym> = t718;

    // 0x1408cd8d3: neg ebx
    *(bytes<0>*)<sym> = t719;

    // 0x1408cd8d8: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t720;

    // 0x1408cd8e2: and r8d, r12d
    *(bytes<0>*)<sym> = t721;

    // 0x1408cd8e5: or r8d, edi
    *(bytes<0>*)<sym> = t722;

    // 0x1408cd8e8: add r8d, r9d
    *(bytes<0>*)<sym> = t723;

    // 0x1408cd8eb: cmp ecx, esi
    *(bytes<0>*)<sym> = t724;

    // 0x1408cd8f1: sub edx, r8d
    *(bytes<0>*)<sym> = t725;

    // 0x1408cd901: add edx, 0xfffffd29
    *(bytes<0>*)<sym> = t726;

    // 0x1408cd919: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7213;

    // 0x1408cd9e3: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v7472;

    // 0x1408cd9f1: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v7494;

    // 0x1408cdb2a: mov qword ptr [rax + r9], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x1b;
    *(uint8_t*)0x7fff001feca1 = 0xd;
    *(uint64_t*)0x7fff001feca0 = v7817;

    // 0x1408cdb2e: mov eax, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t687;

    // 0x1408cdb40: mov r9d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t671;

    // 0x1408cdb58: mov eax, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t655;

    // 0x1408cdb64: movzx eax, al
    *(bytes<0>*)<sym> = t727;
    *(bytes<0>*)<sym> = t728;

    // 0x1408cdbeb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8031;

    // 0x1408cdbf6: mov qword ptr [r15], rax
    *(uint64_t*)0x7fff001fee40 = v8031;

    // 0x1408cdbf9: mov qword ptr [r15 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t729;
    *(uint8_t*)0x7fff001fee4e = t730;
    *(uint8_t*)0x7fff001fee4d = t731;
    *(uint8_t*)0x7fff001fee4c = t732;
    *(uint8_t*)0x7fff001fee4b = t733;
    *(uint8_t*)0x7fff001fee4a = t734;
    *(uint8_t*)0x7fff001fee49 = t735;
    *(uint64_t*)0x7fff001fee48 = v7434;

    // 0x1408cdbfd: mov qword ptr [r15 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t736;
    *(uint8_t*)0x7fff001fee76 = t737;
    *(uint8_t*)0x7fff001fee75 = t738;
    *(uint8_t*)0x7fff001fee74 = t739;
    *(uint8_t*)0x7fff001fee73 = t740;
    *(uint8_t*)0x7fff001fee72 = t741;
    *(uint8_t*)0x7fff001fee71 = t742;
    *(uint64_t*)0x7fff001fee70 = v7532;

    // 0x1408cdc01: mov qword ptr [r15 + 0xe0], rcx
    *(uint64_t*)0x7fff001fef20 = v7960;

    // 0x1408cdc08: mov qword ptr [r15 + 0xd8], rsi
    *(uint64_t*)0x7fff001fef18 = v7952;

    // 0x1408cdc0f: mov qword ptr [r15 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v7984;

    // 0x1408cdc1f: movzx ecx, cl
    *(bytes<0>*)<sym> = t743;
    *(bytes<0>*)<sym> = t744;

    // 0x1408cdc34: mov qword ptr [r15 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t745;
    *(uint8_t*)0x7fff001fef46 = t746;
    *(uint8_t*)0x7fff001fef45 = t747;
    *(uint8_t*)0x7fff001fef44 = t748;
    *(uint8_t*)0x7fff001fef43 = t749;
    *(uint8_t*)0x7fff001fef42 = t750;
    *(uint8_t*)0x7fff001fef41 = t751;
    *(uint64_t*)0x7fff001fef40 = v8157;

    // 0x1408cdc72: mov ebx, r12d
    *(bytes<0>*)<sym> = t752;

    // 0x1408cdc75: shl ebx, cl
    *(bytes<0>*)<sym> = t753;

    // 0x1408cdc77: xor ebx, r12d
    *(bytes<0>*)<sym> = t754;

    // 0x1408cdc86: shr r9d, cl
    *(bytes<0>*)<sym> = t755;

    // 0x1408cdc8d: xor r9d, ebx
    *(bytes<0>*)<sym> = t756;

    // 0x1408cdcaf: shl r10d, cl
    *(bytes<0>*)<sym> = t757;

    // 0x1408cdcbd: xor r10d, r9d
    *(bytes<0>*)<sym> = t758;

    // 0x1408cdccc: imul r10d, ebx
    *(bytes<0>*)<sym> = t759;

    // 0x1408cdd03: mov qword ptr [r15 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v8424;

    // 0x1408cdd7c: mov qword ptr [r15 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8561;

    // 0x1408cdd90: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8582;

    // 0x1406addb3: push rbp
    *(uint8_t*)0x7fff001fee37 = t760;
    *(uint8_t*)0x7fff001fee36 = t761;
    *(uint8_t*)0x7fff001fee35 = t762;
    *(uint8_t*)0x7fff001fee34 = t763;
    *(uint8_t*)0x7fff001fee33 = t764;
    *(uint8_t*)0x7fff001fee32 = t765;
    *(uint8_t*)0x7fff001fee31 = t766;
    *(uint64_t*)0x7fff001fee30 = v8767;

    // 0x1406addc1: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v8757;

    // 0x1406addee: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe2dfc77e2be89fb;

    // 0x1406addf5: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8838;

    // 0x1406ade09: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe2dfc77e2be89fc;

    // 0x1406ade1c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2ced2711b85934fa;

    // 0x1406ade23: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v8887;

    // 0x1406ade33: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2ced2711b85934f9;

    // 0x1406ade3a: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v8917;

    // 0x1406ade44: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8868;

    // 0x1406ade71: mov r9d, edx
    *(bytes<0>*)<sym> = t767;

    // 0x1406ade74: and r9d, ebx
    *(bytes<0>*)<sym> = t768;

    // 0x1406ade77: lea edi, [rdx + 0x10]
    *(bytes<0>*)<sym> = t769;

    // 0x1406ade7a: and edi, ebx
    *(bytes<0>*)<sym> = t770;

    // 0x1406ade83: mov r11d, r10d
    *(bytes<0>*)<sym> = t771;

    // 0x1406ade86: and r11d, ebx
    *(bytes<0>*)<sym> = t772;

    // 0x1406ade89: cmp edi, r9d
    *(bytes<0>*)<sym> = t773;

    // 0x1406ade8c: adc r10d, 0
    *(bytes<0>*)<sym> = t774;

    // 0x1406ade90: and ebx, r10d
    *(bytes<0>*)<sym> = t775;

    // 0x1406ade9a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t776;
    *(uint8_t*)0x7fff001fedde = t777;
    *(uint8_t*)0x7fff001feddd = t778;
    *(uint8_t*)0x7fff001feddc = t779;
    *(uint8_t*)0x7fff001feddb = t780;
    *(uint8_t*)0x7fff001fedda = t781;
    *(uint8_t*)0x7fff001fedd9 = t782;
    *(uint64_t*)0x7fff001fedd8 = v8807;

    // 0x1406adea5: cmp ebx, r11d
    *(bytes<0>*)<sym> = t783;

    // 0x1406adeb6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x1;
    *(uint8_t*)0x7fff001feda6 = 0xd8;
    *(uint8_t*)0x7fff001feda5 = 0x1c;
    *(uint8_t*)0x7fff001feda4 = 0x5a;
    *(uint8_t*)0x7fff001feda3 = 0xe4;
    *(uint8_t*)0x7fff001feda2 = 0x18;
    *(uint8_t*)0x7fff001feda1 = 0x63;
    *(uint64_t*)0x7fff001feda0 = v9103;

    // 0x1406adec5: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t784;
    *(uint8_t*)0x7fff001fed2e = t785;
    *(uint8_t*)0x7fff001fed2d = t786;
    *(uint8_t*)0x7fff001fed2c = t787;
    *(uint8_t*)0x7fff001fed2b = t788;
    *(uint8_t*)0x7fff001fed2a = t789;
    *(uint8_t*)0x7fff001fed29 = t790;
    *(uint64_t*)0x7fff001fed28 = v9118;

    // 0x1406aded0: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t791;
    *(uint8_t*)0x7fff001fed06 = t792;
    *(uint8_t*)0x7fff001fed05 = t793;
    *(uint8_t*)0x7fff001fed04 = t794;
    *(uint8_t*)0x7fff001fed03 = t795;
    *(uint8_t*)0x7fff001fed02 = t796;
    *(uint8_t*)0x7fff001fed01 = t797;
    *(uint64_t*)0x7fff001fed00 = v9131;

    // 0x1406adedb: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t798;
    *(uint8_t*)0x7fff001fecf6 = t799;
    *(uint8_t*)0x7fff001fecf5 = t800;
    *(uint8_t*)0x7fff001fecf4 = t801;
    *(uint8_t*)0x7fff001fecf3 = t802;
    *(uint8_t*)0x7fff001fecf2 = t803;
    *(uint8_t*)0x7fff001fecf1 = t804;
    *(uint64_t*)0x7fff001fecf0 = v9144;

    // 0x1406adee9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t805;
    *(uint8_t*)0x7fff001fedce = t806;
    *(uint8_t*)0x7fff001fedcd = t807;
    *(uint8_t*)0x7fff001fedcc = t808;
    *(uint8_t*)0x7fff001fedcb = t809;
    *(uint8_t*)0x7fff001fedca = t810;
    *(uint8_t*)0x7fff001fedc9 = t811;
    *(uint64_t*)0x7fff001fedc8 = v9157;

    // 0x1406adefb: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v9172;

    // 0x1406adf06: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9185;

    // 0x1406adf14: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9198;

    // 0x1406adf22: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t812;
    *(uint8_t*)0x7fff001fecd6 = t813;
    *(uint8_t*)0x7fff001fecd5 = t814;
    *(uint8_t*)0x7fff001fecd4 = t815;
    *(uint8_t*)0x7fff001fecd3 = t816;
    *(uint8_t*)0x7fff001fecd2 = t817;
    *(uint8_t*)0x7fff001fecd1 = t818;
    *(uint64_t*)0x7fff001fecd0 = v9211;

    // 0x1406adf30: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9224;

    // 0x1406adf3b: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t819;
    *(uint8_t*)0x7fff001fecce = t820;
    *(uint8_t*)0x7fff001feccd = t821;
    *(uint8_t*)0x7fff001feccc = t822;
    *(uint8_t*)0x7fff001feccb = t823;
    *(uint8_t*)0x7fff001fecca = t824;
    *(uint8_t*)0x7fff001fecc9 = t825;
    *(uint64_t*)0x7fff001fecc8 = v9237;

    // 0x1406adf49: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t826;
    *(uint8_t*)0x7fff001fecc6 = t827;
    *(uint8_t*)0x7fff001fecc5 = t828;
    *(uint8_t*)0x7fff001fecc4 = t829;
    *(uint8_t*)0x7fff001fecc3 = t830;
    *(uint8_t*)0x7fff001fecc2 = t831;
    *(uint8_t*)0x7fff001fecc1 = t832;
    *(uint64_t*)0x7fff001fecc0 = v9250;

    // 0x1406adf57: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9263;

    // 0x1406adf5b: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x57;
    *(uint8_t*)0x7fff001fecb6 = 0x40;
    *(uint8_t*)0x7fff001fecb5 = 0x51;
    *(uint8_t*)0x7fff001fecb4 = 0xe4;
    *(uint8_t*)0x7fff001fecb3 = 0x90;
    *(uint8_t*)0x7fff001fecb2 = 0x6a;
    *(uint128_t*)0x7fff001fecb0 = 0x574051e4906ad04c;

    // 0x1406adf72: movzx edi, r9w
    *(bytes<0>*)<sym> = t833;
    *(bytes<0>*)<sym> = t834;

    // 0x1406adf9d: mov word ptr [rdi + rcx], si
    *(uint8_t*)0x7fff001fecb1 = 0x30;
    *(uint16_t*)0x7fff001fecb0 = 0x3094;

    // 0x1406adfba: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9370;

    // 0x1406ae074: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xc8;
    *(uint8_t*)0x7fff001fed0e = 0xa;
    *(uint8_t*)0x7fff001fed0d = 0xd7;
    *(uint8_t*)0x7fff001fed0c = 0xbd;
    *(uint8_t*)0x7fff001fed0b = 0xbb;
    *(uint8_t*)0x7fff001fed0a = 0x4d;
    *(uint8_t*)0x7fff001fed09 = 0xda;
    *(uint64_t*)0x7fff001fed08 = v9596;

    // 0x1406ae088: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf1;
    *(uint64_t*)0x7fff001fecf8 = v9617;

    // 0x1406ae0aa: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9669;

    // 0x1406ae0be: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9422;

    // 0x1406ae0ea: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9644;

    // 0x1406ae100: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9780;

    // 0x1406ae112: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x1406ae14d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ae153: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9891;

    // 0x1406ae162: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x1406ae1c4: mov qword ptr [r9 + rbx], rdx
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint64_t*)0x7fff001ff180 = v10002;

    // 0x1406ae245: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10152;

    // 0x1406ae24d: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v9928;

    // 0x1406ae261: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10201;

    // 0x1406ae270: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10218;

    // 0x1406ae285: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10235;

    // 0x1406ae293: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10258;

    // 0x1406ae2a5: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v10289;

    // 0x1406ae2cd: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0xa2;
    *(uint8_t*)0x7fff001fed8e = 0x26;
    *(uint8_t*)0x7fff001fed8d = 0x23;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0xc3;
    *(uint8_t*)0x7fff001fed8a = 0xc3;
    *(uint8_t*)0x7fff001fed89 = 0x7f;
    *(uint64_t*)0x7fff001fed88 = v8819;

    // 0x1406ae3c9: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x2d;
    *(uint8_t*)0x7fff001fed7e = 0x40;
    *(uint8_t*)0x7fff001fed7d = 0x19;
    *(uint8_t*)0x7fff001fed7c = 0xe4;
    *(uint8_t*)0x7fff001fed7b = 0x8f;
    *(uint8_t*)0x7fff001fed7a = 0xb5;
    *(uint8_t*)0x7fff001fed79 = 0x50;
    *(uint64_t*)0x7fff001fed78 = v10622;

    // 0x1406ae3d7: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t835;
    *(uint8_t*)0x7fff001fee1e = t836;
    *(uint8_t*)0x7fff001fee1d = t837;
    *(uint8_t*)0x7fff001fee1c = t838;
    *(uint8_t*)0x7fff001fee1b = t839;
    *(uint8_t*)0x7fff001fee1a = t840;
    *(uint8_t*)0x7fff001fee19 = t841;
    *(uint64_t*)0x7fff001fee18 = v10641;

    // 0x1406ae3de: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t842;
    *(uint8_t*)0x7fff001fed46 = t843;
    *(uint8_t*)0x7fff001fed45 = t844;
    *(uint8_t*)0x7fff001fed44 = t845;
    *(uint8_t*)0x7fff001fed43 = t846;
    *(uint8_t*)0x7fff001fed42 = t847;
    *(uint8_t*)0x7fff001fed41 = t848;
    *(uint64_t*)0x7fff001fed40 = v10660;

    // 0x1406ae434: cmp r9, rcx
    *(bytes<0>*)<sym> = t849;

    // 0x1406ae43f: and ecx, esi
    *(bytes<0>*)<sym> = t850;

    // 0x1406ae444: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t851;
    *(uint8_t*)0x7fff001fed56 = t852;
    *(uint8_t*)0x7fff001fed55 = t853;
    *(uint8_t*)0x7fff001fed54 = t854;
    *(uint8_t*)0x7fff001fed53 = t855;
    *(uint8_t*)0x7fff001fed52 = t856;
    *(uint8_t*)0x7fff001fed51 = t857;
    *(uint64_t*)0x7fff001fed50 = v10777;

    // 0x1406ae539: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ae549: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11076;

    // 0x1406ae57f: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0xaf;
    *(uint8_t*)0x7fff001fed5e = 0x67;
    *(uint8_t*)0x7fff001fed5d = 0x5b;
    *(uint8_t*)0x7fff001fed5c = 0x1c;
    *(uint8_t*)0x7fff001fed5b = 0xf4;
    *(uint8_t*)0x7fff001fed5a = 0x17;
    *(uint8_t*)0x7fff001fed59 = 0x5b;
    *(uint64_t*)0x7fff001fed58 = v11147;

    // 0x1406ae651: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11388;

    // 0x1406ae6b3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4e1eeebabebdda4f;

    // 0x1406ae6eb: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11561;

    // 0x1406ae6f9: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x66;
    *(uint8_t*)0x7fff001fed76 = 0xe6;
    *(uint8_t*)0x7fff001fed75 = 0x88;
    *(uint8_t*)0x7fff001fed74 = 0xdb;
    *(uint8_t*)0x7fff001fed73 = 0xc6;
    *(uint8_t*)0x7fff001fed72 = 0x3e;
    *(uint8_t*)0x7fff001fed71 = 0x46;
    *(uint64_t*)0x7fff001fed70 = v11592;

    // 0x1406ae743: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t858;
    *(uint8_t*)0x7fff001fed9e = t859;
    *(uint8_t*)0x7fff001fed9d = t860;
    *(uint8_t*)0x7fff001fed9c = t861;
    *(uint8_t*)0x7fff001fed9b = t862;
    *(uint8_t*)0x7fff001fed9a = t863;
    *(uint8_t*)0x7fff001fed99 = t864;
    *(uint64_t*)0x7fff001fed98 = v11420;

    // 0x1406ae74e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t865;
    *(uint8_t*)0x7fff001fed96 = t866;
    *(uint8_t*)0x7fff001fed95 = t867;
    *(uint8_t*)0x7fff001fed94 = t868;
    *(uint8_t*)0x7fff001fed93 = t869;
    *(uint8_t*)0x7fff001fed92 = t870;
    *(uint8_t*)0x7fff001fed91 = t871;
    *(uint64_t*)0x7fff001fed90 = v11693;

    // 0x1406ae7f3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11896;

    // 0x1406ae80a: cmp r14, rax
    *(bytes<0>*)<sym> = t872;

    // 0x1406ae810: mov edi, ecx
    *(bytes<0>*)<sym> = t873;

    // 0x1406ae812: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t874;
    *(uint32_t*)0x7fff001fedec = t873;

    // 0x1406ae843: and eax, ebx
    *(bytes<0>*)<sym> = t875;

    // 0x1406ae854: cmp r11, rcx
    *(bytes<0>*)<sym> = t876;

    // 0x1406ae891: mov qword ptr [r13 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = t877;
    *(uint8_t*)0x7fff001ff00e = t878;
    *(uint8_t*)0x7fff001ff00d = t879;
    *(uint8_t*)0x7fff001ff00c = t880;
    *(uint8_t*)0x7fff001ff00b = t881;
    *(uint8_t*)0x7fff001ff00a = t882;
    *(uint8_t*)0x7fff001ff009 = t883;
    *(uint64_t*)0x7fff001ff008 = v12085;

    // 0x1406ae8ad: cmp r14, rcx
    *(bytes<0>*)<sym> = t884;

    // 0x1406ae8b4: mov ecx, ebx
    *(bytes<0>*)<sym> = t885;

    // 0x1406ae8b6: and ecx, r11d
    *(bytes<0>*)<sym> = t886;

    // 0x1406ae8b9: and ecx, eax
    *(bytes<0>*)<sym> = t887;

    // 0x1406ae938: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t888;
    *(uint8_t*)0x7fff001fee0e = t889;
    *(uint8_t*)0x7fff001fee0d = t890;
    *(uint8_t*)0x7fff001fee0c = t891;
    *(uint8_t*)0x7fff001fee0b = t892;
    *(uint8_t*)0x7fff001fee0a = t893;
    *(uint8_t*)0x7fff001fee09 = t894;
    *(uint64_t*)0x7fff001fee08 = v12312;

    // 0x1406ae94e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12341;

    // 0x1406ae95d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12368;

    // 0x1406ae9e1: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t895;
    *(uint8_t*)0x7fff001fee46 = t896;
    *(uint8_t*)0x7fff001fee45 = t897;
    *(uint8_t*)0x7fff001fee44 = t898;
    *(uint8_t*)0x7fff001fee43 = t899;
    *(uint8_t*)0x7fff001fee42 = t900;
    *(uint8_t*)0x7fff001fee41 = t901;
    *(uint64_t*)0x7fff001fee40 = v12320;

    // 0x1406ae9e5: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t902;
    *(uint8_t*)0x7fff001fee4e = t903;
    *(uint8_t*)0x7fff001fee4d = t904;
    *(uint8_t*)0x7fff001fee4c = t905;
    *(uint8_t*)0x7fff001fee4b = t906;
    *(uint8_t*)0x7fff001fee4a = t907;
    *(uint8_t*)0x7fff001fee49 = t908;
    *(uint64_t*)0x7fff001fee48 = v12528;

    // 0x1406aea2f: and esi, 0x3ca1a4d
    *(bytes<0>*)<sym> = t909;

    // 0x1406aea35: cmp rdx, r9
    *(bytes<0>*)<sym> = t910;

    // 0x1406aea38: adc eax, 0
    *(bytes<0>*)<sym> = t911;

    // 0x1406aea3e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t912;

    // 0x1406aea41: sbb eax, esi
    *(bytes<0>*)<sym> = t913;

    // 0x1406aea43: add eax, 0x3e50d26
    *(bytes<0>*)<sym> = t914;

    // 0x1406aea64: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t915;
    *(uint8_t*)0x7fff001fee16 = t916;
    *(uint8_t*)0x7fff001fee15 = t917;
    *(uint8_t*)0x7fff001fee14 = t918;
    *(uint8_t*)0x7fff001fee13 = t919;
    *(uint8_t*)0x7fff001fee12 = t920;
    *(uint8_t*)0x7fff001fee11 = t921;
    *(uint64_t*)0x7fff001fee10 = v12310;

    // 0x1406aea89: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t922;
    *(uint8_t*)0x7fff001fee76 = t923;
    *(uint8_t*)0x7fff001fee75 = t924;
    *(uint8_t*)0x7fff001fee74 = t925;
    *(uint8_t*)0x7fff001fee73 = t926;
    *(uint8_t*)0x7fff001fee72 = t927;
    *(uint8_t*)0x7fff001fee71 = t928;
    *(uint64_t*)0x7fff001fee70 = v12764;

    // 0x1406aeac1: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t929;
    *(uint8_t*)0x7fff001fee96 = t930;
    *(uint8_t*)0x7fff001fee95 = t931;
    *(uint8_t*)0x7fff001fee94 = t932;
    *(uint8_t*)0x7fff001fee93 = t933;
    *(uint8_t*)0x7fff001fee92 = t934;
    *(uint8_t*)0x7fff001fee91 = t935;
    *(uint64_t*)0x7fff001fee90 = v12824;

    // 0x1406aeac6: and ebx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t936;

    // 0x1406aeacd: and r11d, ecx
    *(bytes<0>*)<sym> = t937;

    // 0x1406aead0: and ebx, r11d
    *(bytes<0>*)<sym> = t938;

    // 0x1406aeadb: or ebx, eax
    *(bytes<0>*)<sym> = t939;

    // 0x1406aeae3: or ecx, ebx
    *(bytes<0>*)<sym> = t940;

    // 0x1406aeb31: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v12973;

    // 0x1406aeb39: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v12965;

    // 0x1406aeb77: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t941;
    *(uint8_t*)0x7fff001fef2e = t942;
    *(uint8_t*)0x7fff001fef2d = t943;
    *(uint8_t*)0x7fff001fef2c = t944;
    *(uint8_t*)0x7fff001fef2b = t945;
    *(uint8_t*)0x7fff001fef2a = t946;
    *(uint8_t*)0x7fff001fef29 = t947;
    *(uint64_t*)0x7fff001fef28 = v13078;

    // 0x1406aebc4: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t948;
    *(uint8_t*)0x7fff001fef36 = t949;
    *(uint8_t*)0x7fff001fef35 = t950;
    *(uint8_t*)0x7fff001fef34 = t951;
    *(uint8_t*)0x7fff001fef33 = t952;
    *(uint8_t*)0x7fff001fef32 = t953;
    *(uint8_t*)0x7fff001fef31 = t954;
    *(uint64_t*)0x7fff001fef30 = v13143;

    // 0x1406aebf2: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t955;
    *(uint8_t*)0x7fff001fef46 = t956;
    *(uint8_t*)0x7fff001fef45 = t957;
    *(uint8_t*)0x7fff001fef44 = t958;
    *(uint8_t*)0x7fff001fef43 = t959;
    *(uint8_t*)0x7fff001fef42 = t960;
    *(uint8_t*)0x7fff001fef41 = t961;
    *(uint64_t*)0x7fff001fef40 = v13186;

    // 0x1406aec24: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t962;
    *(uint8_t*)0x7fff001fef96 = t963;
    *(uint8_t*)0x7fff001fef95 = t964;
    *(uint8_t*)0x7fff001fef94 = t965;
    *(uint8_t*)0x7fff001fef93 = t966;
    *(uint8_t*)0x7fff001fef92 = t967;
    *(uint8_t*)0x7fff001fef91 = t968;
    *(uint64_t*)0x7fff001fef90 = v13235;

    // 0x1406aecf1: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t969;
    *(uint8_t*)0x7fff001fef9e = t970;
    *(uint8_t*)0x7fff001fef9d = t971;
    *(uint8_t*)0x7fff001fef9c = t972;
    *(uint8_t*)0x7fff001fef9b = t973;
    *(uint8_t*)0x7fff001fef9a = t974;
    *(uint8_t*)0x7fff001fef99 = t975;
    *(uint64_t*)0x7fff001fef98 = v13495;

    // 0x1406aed31: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13558;

    // 0x1406aeddf: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t976;
    *(uint8_t*)0x7fff001fefde = t977;
    *(uint8_t*)0x7fff001fefdd = t978;
    *(uint8_t*)0x7fff001fefdc = t979;
    *(uint8_t*)0x7fff001fefdb = t980;
    *(uint8_t*)0x7fff001fefda = t981;
    *(uint8_t*)0x7fff001fefd9 = t982;
    *(uint64_t*)0x7fff001fefd8 = v13717;

    // 0x14043235b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x23;
    *(uint64_t*)0x7fff001fee38 = 0x140432360;

    // 0x140432368: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x23;
    *(uint64_t*)0x7fff001feff8 = 0x14043236c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t983;
    *(uint8_t*)0x7fff001feff6 = t984;
    *(uint8_t*)0x7fff001feff5 = t985;
    *(uint8_t*)0x7fff001feff4 = t986;
    *(uint8_t*)0x7fff001feff3 = t987;
    *(uint8_t*)0x7fff001feff2 = t988;
    *(uint8_t*)0x7fff001feff1 = t989;
    *(uint64_t*)0x7fff001feff0 = v13940;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t990;
    *(uint8_t*)0x7fff001fefee = t991;
    *(uint8_t*)0x7fff001fefed = t992;
    *(uint8_t*)0x7fff001fefec = t993;
    *(uint8_t*)0x7fff001fefeb = t994;
    *(uint8_t*)0x7fff001fefea = t995;
    *(uint8_t*)0x7fff001fefe9 = t996;
    *(uint64_t*)0x7fff001fefe8 = v13948;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t997;
    *(uint8_t*)0x7fff001fefe6 = t998;
    *(uint8_t*)0x7fff001fefe5 = t999;
    *(uint8_t*)0x7fff001fefe4 = t1000;
    *(uint8_t*)0x7fff001fefe3 = t1001;
    *(uint8_t*)0x7fff001fefe2 = t1002;
    *(uint8_t*)0x7fff001fefe1 = t1003;
    *(uint64_t*)0x7fff001fefe0 = v13980;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1004;
    *(uint8_t*)0x7fff001fefde = t1005;
    *(uint8_t*)0x7fff001fefdd = t1006;
    *(uint8_t*)0x7fff001fefdc = t1007;
    *(uint8_t*)0x7fff001fefdb = t1008;
    *(uint8_t*)0x7fff001fefda = t1009;
    *(uint8_t*)0x7fff001fefd9 = t1010;
    *(uint64_t*)0x7fff001fefd8 = v13978;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x6bca965e8af34b96: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x6bca965e8af34b98: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x6bca965e8af34b9a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0x6bca965e8af34b9c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0x6bca965e8af34b9e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0x6bca965e8af34ba0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0x6bca965e8af34ba2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x6bca965e8af34ba4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x6bca965e8af34ba6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x6bca965e8af34ba8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x6bca965e8af34baa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x6bca965e8af34bac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x6bca965e8af34bae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x6bca965e8af34bb0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x6bca965e8af34bb2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x6bca965e8af34bb4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x6bca965e8af34bb6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x6bca965e8af34bb8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0x6bca965e8af34bba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x6bca965e8af34bbc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x6bca965e8af34bbe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0x6bca965e8af34bc0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0x6bca965e8af34bc2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0x6bca965e8af34bc4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0x6bca965e8af34bc6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0x6bca965e8af34bc8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0x6bca965e8af34bca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0x6bca965e8af34bcc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0x6bca965e8af34bce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0x6bca965e8af34bd0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0x6bca965e8af34bd2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;

    // 0x6bca965e8af34bd4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0x6bca965e8af34bd6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0x6bca965e8af34bd8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0x6bca965e8af34bda: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0x6bca965e8af34bdc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;

    // 0x6bca965e8af34bde: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1047;
    *(uint8_t*)0x0 = t1047;

    // 0x6bca965e8af34be0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;

    // 0x6bca965e8af34be2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0x6bca965e8af34be4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0x6bca965e8af34be6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;
```
